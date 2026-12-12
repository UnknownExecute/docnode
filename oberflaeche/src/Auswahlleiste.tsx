import { useState } from "react";
import { formatiereTag, mehrzahl, stufenName } from "./hilfen";
import type { Berichtsdokument, Lenkungsaenderung, Stufe } from "./typen";

type Frage = { text: string; knopf: string; tun: () => void };

/** Aktionen für mehrere ausgewählte Dokumente auf einmal: Stufe bestätigen, Vorschläge
 *  übernehmen, freigeben, Prüfdatum setzen. Jede Aktion fragt nach, weil der Mensch damit
 *  über jedes der Dokumente selbst entscheidet. */
export function Auswahlleiste(props: {
  dokumente: Berichtsdokument[];
  stufen: Stufe[];
  gesperrt: boolean;
  einstufen: (pfade: string[], stufe: string | "vorschlag") => void;
  lenken: (pfade: string[], aenderung: Lenkungsaenderung) => void;
  hebeAuf: () => void;
}) {
  const { dokumente, stufen, gesperrt, einstufen, lenken, hebeAuf } = props;
  const [stufe, setzeStufe] = useState(stufen[0]?.kennung ?? "");
  const [datum, setzeDatum] = useState("");
  const [frage, setzeFrage] = useState<Frage | null>(null);

  const alle = dokumente.map((d) => d.pfad);
  const mitVorschlag = dokumente.filter((d) => d.vorschlag).map((d) => d.pfad);
  // Was am Dokument selbst schon freigegeben ist, behält seine Freigabe (wer, wann).
  const freigebbar = dokumente.filter((d) => !(d.lenkung_von === null && d.freigegeben_von)).map((d) => d.pfad);
  const anzahl = (pfade: string[]) => mehrzahl(pfade.length, "Dokument", "Dokumente");
  const rest = (pfade: string[], grund: string) =>
    pfade.length < alle.length ? ` ${alle.length - pfade.length} der ausgewählten ${grund} und bleiben unberührt.` : "";

  function frageNach(neu: Frage) {
    setzeFrage({ ...neu, tun: () => { setzeFrage(null); neu.tun(); } });
  }

  return (
    <div className="auswahlleiste" role="group" aria-label="Auswahl">
      <p className="auswahl-kopf">
        <strong>{anzahl(alle)} ausgewählt</strong>
        <button type="button" className="still" onClick={hebeAuf}>
          Auswahl aufheben
        </button>
      </p>
      <div className="auswahl-aktionen">
        <select aria-label="Stufe für die Auswahl" value={stufe} onChange={(e) => setzeStufe(e.target.value)}>
          {stufen.map((s) => (
            <option key={s.kennung} value={s.kennung}>
              {s.name}
            </option>
          ))}
        </select>
        <button
          type="button"
          className="haupt"
          disabled={gesperrt || !stufe}
          onClick={() =>
            frageNach({
              text: `${anzahl(alle)} als „${stufenName(stufen, stufe)}“ bestätigen? Sie bestätigen damit jede dieser Einstufungen selbst.`,
              knopf: `Ja, ${alle.length} bestätigen`,
              tun: () => einstufen(alle, stufe),
            })
          }
        >
          Stufe bestätigen
        </button>
        <button
          type="button"
          disabled={gesperrt || mitVorschlag.length === 0}
          onClick={() =>
            frageNach({
              text:
                `Für ${anzahl(mitVorschlag)} den Vorschlag als bestätigte Stufe übernehmen? Sie bestätigen damit jede dieser Einstufungen selbst.` +
                rest(mitVorschlag, "haben keinen Vorschlag"),
              knopf: `Ja, ${mitVorschlag.length} übernehmen`,
              tun: () => einstufen(mitVorschlag, "vorschlag"),
            })
          }
        >
          Vorschläge übernehmen
        </button>
        <button
          type="button"
          disabled={gesperrt || freigebbar.length === 0}
          onClick={() =>
            frageNach({
              text:
                `${anzahl(freigebbar)} freigeben? Die Freigabe wird mit Ihrem Namen und dem heutigen Tag eingetragen.` +
                rest(freigebbar, "sind schon freigegeben"),
              knopf: `Ja, ${freigebbar.length} freigeben`,
              tun: () => lenken(freigebbar, { freigabe: "erteilen" }),
            })
          }
        >
          Freigeben
        </button>
        <input
          type="date"
          aria-label="Prüfdatum für die Auswahl"
          value={datum}
          onChange={(e) => setzeDatum(e.target.value)}
        />
        <button
          type="button"
          disabled={gesperrt || !datum}
          onClick={() =>
            frageNach({
              text: `Für ${anzahl(alle)} das Prüfdatum ${formatiereTag(datum)} setzen?`,
              knopf: `Ja, für ${alle.length} setzen`,
              tun: () => lenken(alle, { pruefdatum: datum }),
            })
          }
        >
          Prüfdatum setzen
        </button>
      </div>
      {frage && (
        <div className="rueckfrage sammelfrage" role="alertdialog" aria-label="Auswahl ändern">
          <p>{frage.text}</p>
          <button type="button" className="haupt" disabled={gesperrt} onClick={frage.tun}>
            {frage.knopf}
          </button>
          <button type="button" onClick={() => setzeFrage(null)}>
            Abbrechen
          </button>
        </div>
      )}
    </div>
  );
}

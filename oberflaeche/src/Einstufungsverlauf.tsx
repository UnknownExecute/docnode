import { useEffect, useState } from "react";
import { holeVerlauf } from "./api";
import { formatiereZeitpunkt, stufenName } from "./hilfen";
import type { Stufe, Verlaufseintrag } from "./typen";

/** Alle Entscheidungen, neueste zuerst. Lädt erst beim Aufklappen. */
export function Einstufungsverlauf(props: { ordner: string; stand: number; stufen: Stufe[] }) {
  const { ordner, stand, stufen } = props;
  const [offen, setzeOffen] = useState(false);
  const [eintraege, setzeEintraege] = useState<Verlaufseintrag[] | null>(null);
  const [fehler, setzeFehler] = useState<string | null>(null);

  useEffect(() => {
    if (!offen) return;
    const abbruch = new AbortController();
    holeVerlauf(abbruch.signal)
      .then((daten) => {
        setzeEintraege(daten);
        setzeFehler(null);
      })
      .catch((f: Error) => {
        if (!abbruch.signal.aborted) setzeFehler(f.message);
      });
    return () => abbruch.abort();
  }, [offen, stand]);

  // Der Dienst kennt hier keinen Parameter `ordner`, deshalb wird nach dem Pfadanfang gefiltert.
  const sichtbar = (eintraege ?? []).filter(
    (e) => !ordner || e.pfad === ordner || e.pfad.startsWith(`${ordner}/`),
  );

  return (
    <details className="aufklapper" onToggle={(e) => setzeOffen((e.target as HTMLDetailsElement).open)}>
      <summary>Verlauf der Einstufungen</summary>
      {fehler && (
        <p className="meldung fehler" role="alert">
          {fehler}
        </p>
      )}
      {eintraege && sichtbar.length === 0 && (
        <p className="leer-hinweis">Noch keine Entscheidungen festgehalten.</p>
      )}
      {sichtbar.length > 0 && (
        <div className="tabellenrahmen">
          <table className="tabelle">
            <thead>
              <tr>
                <th scope="col">Wann</th>
                <th scope="col">Wer</th>
                <th scope="col">Ziel</th>
                <th scope="col">Entscheidung</th>
                <th scope="col">Vorschlag damals</th>
                <th scope="col">Anmerkung</th>
              </tr>
            </thead>
            <tbody>
              {sichtbar.map((e, i) => (
                <tr key={`${e.am}-${e.pfad}-${i}`}>
                  <td>{formatiereZeitpunkt(e.am)}</td>
                  <td>{e.von}</td>
                  <td>
                    <span className="angabe">{e.ziel === "ordner" ? "Ordner" : "Datei"}</span>{" "}
                    <span className="dateipfad">{e.pfad}</span>
                  </td>
                  <td>{e.stufe ? stufenName(stufen, e.stufe) : "zurückgenommen"}</td>
                  <td className="angabe">{stufenName(stufen, e.vorschlag)}</td>
                  <td>{e.anmerkung}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </details>
  );
}

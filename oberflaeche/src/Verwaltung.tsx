import { useCallback, useEffect, useState } from "react";
import { holeProtokoll, holeRechteverwaltung, starteRechteabgleich } from "./api";
import { formatiereZeitpunkt, mehrzahl, relativeZeit } from "./hilfen";
import type { Protokolleintrag, Rechteverwaltung } from "./typen";

const VORGANG: Record<string, string> = {
  anmeldung: "Anmeldung",
  abmeldung: "Abmeldung",
  suche: "Suche",
  vorschau: "Vorschau",
  datei: "Datei angesehen",
};

function meldung(fehler: unknown): string {
  return fehler instanceof Error ? fehler.message : "Der Dienst antwortet nicht.";
}

/** Woran es bei einem Ordner hängt, in Worten. Leer heißt: in Ordnung. */
export function rechteHinweis(
  ordner: Rechteverwaltung["ordner"][number],
  hoechstalterStunden: number,
  jetzt: number = Date.now(),
): string {
  if (ordner.dateien === 0) return "Keine Dateien im Index. Kann der Dienst den Ordner lesen?";
  if (ordner.pfade === 0) return "Keine Rechte gelesen. Niemand findet hier etwas.";
  if (!ordner.freigaberechte) return "Freigaberechte fehlen. Niemand findet hier etwas.";
  if (hoechstalterStunden > 0 && ordner.gelesen && jetzt / 1000 - ordner.gelesen > hoechstalterStunden * 3600) {
    return "Rechte sind zu alt. Niemand findet hier etwas, bis der Abgleich wieder läuft.";
  }
  const ohne = ordner.dateien - ordner.dateien_mit_rechten;
  if (ohne > 0) {
    return `${mehrzahl(ohne, "Datei", "Dateien")} ohne Rechte, bis zum nächsten Abgleich unsichtbar.`;
  }
  return "";
}

/** Verwaltung im Firmenbetrieb: Stand der Windows-Rechte und Protokoll der Zugriffe. */
export function Verwaltung() {
  const [rechte, setzeRechte] = useState<Rechteverwaltung | null>(null);
  const [eintraege, setzeEintraege] = useState<Protokolleintrag[] | null>(null);
  const [benutzer, setzeBenutzer] = useState("");
  const [fehler, setzeFehler] = useState<string | null>(null);

  const ladeRechte = useCallback(async () => {
    try {
      setzeRechte(await holeRechteverwaltung());
      setzeFehler(null);
    } catch (f) {
      setzeFehler(meldung(f));
    }
  }, []);

  const ladeProtokoll = useCallback(async (name: string) => {
    try {
      setzeEintraege((await holeProtokoll(name.trim() || null)).eintraege);
      setzeFehler(null);
    } catch (f) {
      setzeFehler(meldung(f));
    }
  }, []);

  useEffect(() => {
    void ladeRechte();
    const takt = window.setInterval(() => void ladeRechte(), 5000);
    return () => window.clearInterval(takt);
  }, [ladeRechte]);

  useEffect(() => {
    void ladeProtokoll("");
  }, [ladeProtokoll]);

  async function gleicheAb() {
    try {
      await starteRechteabgleich();
    } catch (f) {
      setzeFehler(meldung(f));
    }
    void ladeRechte();
  }

  const abgleich = rechte?.abgleich ?? null;

  return (
    <div className="bericht verwaltung">
      <div className="bericht-kopf">
        <div className="bericht-titel">
          <h1>Verwaltung</h1>
          <p className="bericht-stand">Stand der Windows-Rechte und Protokoll der Zugriffe.</p>
        </div>
      </div>
      {fehler && (
        <p className="meldung fehler" role="alert">
          {fehler}
        </p>
      )}

      <section className="bericht-teil" aria-labelledby="verwaltung-rechte">
        <h2 id="verwaltung-rechte">Windows-Rechte</h2>
        {rechte && (
          <>
            <p className="angabe">
              {abgleich === null
                ? "Der Rechteabgleich ist in diesem Dienst abgeschaltet."
                : abgleich.laeuft
                  ? "Der Abgleich läuft gerade."
                  : `Letzter Abgleich ${relativeZeit(abgleich.zeit)}, nächster alle ${rechte.abgleich_minuten} Minuten.`}{" "}
              {mehrzahl(rechte.konten.aktiv, "Konto", "Konten")} aktiv, {rechte.konten.gesperrt}{" "}
              gesperrt.
              {rechte.hoechstalter_stunden > 0 &&
                ` Rechte, die älter als ${rechte.hoechstalter_stunden} Stunden sind, zählen nicht mehr.`}
            </p>
            {abgleich !== null && abgleich.fehler.length > 0 && (
              <ul className="meldung fehler" role="alert" aria-label="Fehler beim letzten Abgleich">
                {abgleich.fehler.map((zeile) => (
                  <li key={zeile}>{zeile}</li>
                ))}
              </ul>
            )}
            {rechte.ordner.length === 0 ? (
              <p className="leer-hinweis">Noch keine Ordner im Index.</p>
            ) : (
              <div className="tabellenrahmen">
                <table className="tabelle">
                  <thead>
                    <tr>
                      <th scope="col">Ordner</th>
                      <th scope="col" className="zahl">
                        Dateien
                      </th>
                      <th scope="col" className="zahl">
                        mit Rechten
                      </th>
                      <th scope="col">Rechte gelesen</th>
                      <th scope="col">Hinweis</th>
                    </tr>
                  </thead>
                  <tbody>
                    {rechte.ordner.map((o) => {
                      const hinweis = rechteHinweis(o, rechte.hoechstalter_stunden);
                      return (
                        <tr key={o.kennung}>
                          <th scope="row">{o.kennung}</th>
                          <td className="zahl">{o.dateien}</td>
                          <td className="zahl">{o.dateien_mit_rechten}</td>
                          <td>{o.gelesen ? formatiereZeitpunkt(o.gelesen) : "noch nie"}</td>
                          <td className={hinweis ? "warnhinweis" : undefined}>{hinweis || "in Ordnung"}</td>
                        </tr>
                      );
                    })}
                  </tbody>
                </table>
              </div>
            )}
            {abgleich !== null && (
              <div>
                <button type="button" onClick={() => void gleicheAb()} disabled={abgleich.laeuft}>
                  Rechte jetzt abgleichen
                </button>
              </div>
            )}
          </>
        )}
      </section>

      <section className="bericht-teil" aria-labelledby="verwaltung-protokoll">
        <h2 id="verwaltung-protokoll">Protokoll</h2>
        <p className="angabe">
          Wer wann gesucht und welche Dateien gesehen hat, neueste zuerst. Inhalte und Kennwörter stehen nicht
          darin.
        </p>
        <form
          className="protokoll-filter"
          onSubmit={(e) => {
            e.preventDefault();
            void ladeProtokoll(benutzer);
          }}
        >
          <label>
            Benutzer
            <input value={benutzer} onChange={(e) => setzeBenutzer(e.target.value)} spellCheck={false} />
          </label>
          <button type="submit">Anzeigen</button>
        </form>
        {eintraege !== null &&
          (eintraege.length === 0 ? (
            <p className="leer-hinweis">Keine Einträge.</p>
          ) : (
            <div className="tabellenrahmen">
              <table className="tabelle">
                <thead>
                  <tr>
                    <th scope="col">Zeit</th>
                    <th scope="col">Benutzer</th>
                    <th scope="col">Vorgang</th>
                    <th scope="col">Frage</th>
                    <th scope="col">Dateien</th>
                  </tr>
                </thead>
                <tbody>
                  {eintraege.map((e, nr) => (
                    <tr key={`${e.zeit}-${nr}`}>
                      <td>{formatiereZeitpunkt(Date.parse(e.zeit) / 1000)}</td>
                      <td>{e.benutzer}</td>
                      <td className={e.abgelehnt ? "warnhinweis" : undefined}>
                        {VORGANG[e.werkzeug] ?? e.werkzeug}
                        {e.abgelehnt ? ` abgelehnt (${e.abgelehnt})` : ""}
                      </td>
                      <td>{e.frage ?? ""}</td>
                      <td title={e.dateien.join("\n")}>
                        {e.dateien.length === 1
                          ? e.dateien[0]
                          : e.dateien.length > 1
                            ? `${e.dateien.length} Dateien`
                            : ""}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          ))}
      </section>
    </div>
  );
}

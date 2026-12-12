import { useState } from "react";
import type { Einstufen } from "./Bericht";
import { formatiereDatum, statusName, stufenName, verteilung } from "./hilfen";
import type { Berichtsordner, Stufe } from "./typen";

/** Ordner mit Vorschlag und bestätigter Stufe. Die Auswahl legt die Stufe des Ordners fest. */
export function Ordnertabelle(props: {
  ordner: Berichtsordner[];
  stufen: Stufe[];
  gewaehlt: string | null;
  waehle: (pfad: string) => void;
  einstufen: Einstufen;
}) {
  const { ordner, stufen, gewaehlt, waehle, einstufen } = props;
  const [fehler, setzeFehler] = useState<string | null>(null);
  const [beschaeftigt, setzeBeschaeftigt] = useState<string | null>(null);

  async function lege(pfad: string, stufe: string) {
    setzeBeschaeftigt(pfad);
    setzeFehler(await einstufen("ordner", [pfad], stufe || null));
    setzeBeschaeftigt(null);
  }

  if (ordner.length === 0) return <p className="leer-hinweis">Keine Ordner im Index.</p>;

  return (
    <>
      {fehler && (
        <p className="meldung fehler" role="alert">
          {fehler}
        </p>
      )}
      <div className="tabellenrahmen">
        <table className="tabelle">
          <thead>
            <tr>
              <th scope="col">Ordner</th>
              <th scope="col" className="zahl">
                Dokumente
              </th>
              <th scope="col">Vorschlag</th>
              <th scope="col">Verteilung der Vorschläge</th>
              <th scope="col">Bestätigt</th>
              <th scope="col">Stufe des Ordners</th>
              <th scope="col" className="zahl">
                mit pers. Daten
              </th>
              <th scope="col" className="zahl">
                offen
              </th>
              <th scope="col" className="zahl">
                Hinweise
              </th>
            </tr>
          </thead>
          <tbody>
            {ordner.map((o) => {
              // Unterordner stehen eingerückt nur mit ihrem Namen da, der ganze Pfad steht im Titel.
              const tiefe = Math.min(5, o.pfad.split("/").length - 1);
              return (
                <tr key={o.pfad} className={o.pfad === gewaehlt ? "gewaehlt" : undefined}>
                  <th scope="row">
                    <button
                      type="button"
                      className={`verweis tiefe-${tiefe}`}
                      aria-label={o.pfad}
                      title={`${o.pfad}: Dokumente in diesem Ordner zeigen`}
                      onClick={() => waehle(o.pfad)}
                    >
                      {tiefe === 0 ? o.pfad : o.pfad.split("/").pop()}
                    </button>
                  </th>
                  <td className="zahl">{o.dokumente}</td>
                  <td>
                    <span className="vorschlag">{stufenName(stufen, o.vorschlag)}</span>
                  </td>
                  <td className="angabe">{verteilung(stufen, o.je_stufe)}</td>
                  <td>
                    {o.status === "offen" ? (
                      <span className="angabe">offen</span>
                    ) : (
                      <>
                        <strong>{stufenName(stufen, o.stufe)}</strong>{" "}
                        <span className="angabe">
                          {statusName(o.status)}
                          {o.bestaetigt_von && ` von ${o.bestaetigt_von}`}
                          {o.bestaetigt_am && ` am ${formatiereDatum(o.bestaetigt_am)}`}
                        </span>
                      </>
                    )}
                  </td>
                  <td>
                    <select
                      aria-label={`Stufe für Ordner ${o.pfad}`}
                      value={o.status === "bestaetigt" ? (o.stufe ?? "") : ""}
                      disabled={beschaeftigt !== null}
                      onChange={(e) => void lege(o.pfad, e.target.value)}
                    >
                      <option value="">nicht festgelegt</option>
                      {stufen.map((s) => (
                        <option key={s.kennung} value={s.kennung}>
                          {s.name}
                        </option>
                      ))}
                    </select>
                  </td>
                  <td className="zahl">{o.mit_personendaten}</td>
                  <td className="zahl">{o.offen}</td>
                  <td className={o.abweichungen > 0 ? "zahl warnung" : "zahl"}>{o.abweichungen}</td>
                </tr>
              );
            })}
          </tbody>
        </table>
      </div>
      <p className="angabe">
        Eine Stufe für einen Ordner gilt für alles darunter, solange ein Dokument oder Unterordner
        nicht eigens eingestuft ist. „nicht festgelegt“ nimmt die Entscheidung zurück.
      </p>
    </>
  );
}

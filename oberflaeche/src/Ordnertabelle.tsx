import { useState } from "react";
import type { Einstufen, Lenken } from "./Bericht";
import {
  formatiereDatum, formatiereTag, freigabeText, istUeberfaellig, statusName, stufenName, verteilung,
} from "./hilfen";
import { Freigabeknopf, Pruefdatumsfeld } from "./Lenkungsaktionen";
import type { Berichtsordner, Lenkungsaenderung, Stufe } from "./typen";

/** Ordner mit Vorschlag, bestätigter Stufe, Freigabe und Prüfdatum.
 *  Die Auswahl legt die Stufe des Ordners fest. */
export function Ordnertabelle(props: {
  ordner: Berichtsordner[];
  stufen: Stufe[];
  gewaehlt: string | null;
  waehle: (pfad: string) => void;
  einstufen: Einstufen;
  lenken: Lenken;
}) {
  const { ordner, stufen, gewaehlt, waehle, einstufen, lenken } = props;
  const [fehler, setzeFehler] = useState<string | null>(null);
  const [beschaeftigt, setzeBeschaeftigt] = useState<string | null>(null);

  async function lege(pfad: string, stufe: string) {
    setzeBeschaeftigt(pfad);
    setzeFehler(await einstufen("ordner", [pfad], stufe || null));
    setzeBeschaeftigt(null);
  }

  async function lenke(pfad: string, aenderung: Lenkungsaenderung) {
    setzeBeschaeftigt(pfad);
    setzeFehler(await lenken("ordner", [pfad], aenderung));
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
              <th scope="col">Freigabe</th>
              <th scope="col">Prüfdatum</th>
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
                  <td>
                    <div className="lenkung">
                      <span className={o.freigegeben_von ? undefined : "angabe"}>
                        {freigabeText(o.freigegeben_von, o.freigegeben_am)}
                        {o.lenkung_von && (o.freigegeben_von || o.pruefdatum) ? ` (über Ordner ${o.lenkung_von})` : ""}
                      </span>
                      <Freigabeknopf
                        freigegeben={!o.lenkung_von && !!o.freigegeben_von}
                        gesperrt={beschaeftigt !== null}
                        lenken={(aenderung) => void lenke(o.pfad, aenderung)}
                      />
                    </div>
                  </td>
                  <td>
                    <div className="lenkung">
                      {o.pruefdatum ? (
                        <span>
                          {formatiereTag(o.pruefdatum)}
                          {istUeberfaellig(o.pruefdatum) && <span className="kennzeichen faellig">überfällig</span>}
                        </span>
                      ) : (
                        <span className="angabe">keines</span>
                      )}
                      <Pruefdatumsfeld
                        name={`Ordner ${o.pfad}`}
                        pruefdatum={o.lenkung_von ? null : o.pruefdatum}
                        gesperrt={beschaeftigt !== null}
                        lenken={(aenderung) => void lenke(o.pfad, aenderung)}
                      />
                    </div>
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
        Freigabe und Prüfdatum eines Ordners gelten ebenso für alles darunter, solange dort nichts
        Eigenes eingetragen ist.
      </p>
    </>
  );
}

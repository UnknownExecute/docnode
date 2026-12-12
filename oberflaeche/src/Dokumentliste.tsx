import { useEffect, useRef, useState } from "react";
import { Auswahlleiste } from "./Auswahlleiste";
import { holeBerichtsdokumente } from "./api";
import type { Einstufen, Lenken } from "./Bericht";
import {
  formatiereDatum, formatiereGroesse, formatiereTag, freigabeText, istUeberfaellig, mehrzahl, ordnerAnzeige,
  stufenName,
} from "./hilfen";
import { Lenkungsaktionen } from "./Lenkungsaktionen";
import type {
  Berichtsdokument, Datenart, Dokumentfilter, Einstufungsstatus, Lenkungsaenderung, NurFilter, Stufe,
} from "./typen";

const SEITE = 100; // so viele Dokumente je Abruf
const HOECHSTENS = 500; // mehr gibt der Dienst in einem Abruf nicht her

const SCHWERE: Record<string, string> = {
  besonders: "besondere Kategorie",
  hoch: "hoher Schutzbedarf",
};

function Dokument(props: {
  dokument: Berichtsdokument;
  stufen: Stufe[];
  gesperrt: boolean;
  ausgewaehlt: boolean;
  waehle: (ausgewaehlt: boolean) => void;
  einstufen: (pfade: string[], stufe: string | null | "vorschlag") => void;
  lenken: (pfade: string[], aenderung: Lenkungsaenderung) => void;
  zeigeVorschau: (dokument: Berichtsdokument) => void;
}) {
  const { dokument: d, stufen, gesperrt, ausgewaehlt, waehle, einstufen, lenken, zeigeVorschau } = props;
  // Vom Ordner Geerbtes lässt sich nur am Ordner ändern, am Dokument nur durch eine eigene Angabe ersetzen.
  const eigen = d.lenkung_von === null;
  const ueberOrdner = eigen ? "" : ` (über Ordner ${d.lenkung_von})`;
  const [wahl, setzeWahl] = useState<string | null>(null);
  const gewaehlt = wahl ?? d.stufe ?? d.vorschlag ?? stufen[0]?.kennung ?? "";

  return (
    <li className={d.abweichung ? "karte dokument mit-hinweis" : "karte dokument"}>
      <div className="dokument-angaben">
        <p className="karten-kopf">
          <input
            type="checkbox"
            className="auswahl-haken"
            aria-label={`${d.name} auswählen`}
            checked={ausgewaehlt}
            onChange={(e) => waehle(e.target.checked)}
          />
          <button type="button" className="verweis dokument-name" onClick={() => zeigeVorschau(d)}>
            {d.name}
          </button>
          <span className="angabe">
            {ordnerAnzeige(d.pfad)} · {formatiereGroesse(d.groesse)} · geändert{" "}
            {formatiereDatum(d.geaendert)}
          </span>
        </p>

        {d.abweichung && (
          <p className="meldung hinweis abweichung" role="note">
            <strong>Zu prüfen:</strong> {d.abweichung}
          </p>
        )}
        {d.fehler && <p className="warnung">Nicht lesbar: {d.fehler}</p>}

        <p>
          <span className="angabe">Vorschlag:</span>{" "}
          <span className="vorschlag">{stufenName(stufen, d.vorschlag)}</span>
          {d.gruende.length > 0 && <span className="angabe"> – {d.gruende.join("; ")}</span>}
        </p>
        <p>
          <span className="angabe">Gültig:</span>{" "}
          {d.status === "offen" ? (
            <span className="offen">noch nicht bestätigt</span>
          ) : (
            <>
              <strong>{stufenName(stufen, d.stufe)}</strong>{" "}
              <span className="angabe">
                {d.status === "geerbt"
                  ? `vom Ordner ${d.geerbt_von ?? ""} übernommen`
                  : "für dieses Dokument bestätigt"}
                {d.bestaetigt_von && `, von ${d.bestaetigt_von}`}
                {d.bestaetigt_am && ` am ${formatiereDatum(d.bestaetigt_am)}`}
              </span>
            </>
          )}
        </p>

        <p>
          <span className="angabe">Freigabe:</span>{" "}
          {d.freigegeben_von ? (
            <>
              {freigabeText(d.freigegeben_von, d.freigegeben_am)}
              <span className="angabe">{ueberOrdner}</span>
            </>
          ) : (
            <span className={d.status === "offen" ? "angabe" : "offen"}>nicht freigegeben</span>
          )}
        </p>
        <p>
          <span className="angabe">Prüfdatum:</span>{" "}
          {d.pruefdatum ? (
            <>
              {formatiereTag(d.pruefdatum)}
              {istUeberfaellig(d.pruefdatum) && <span className="kennzeichen faellig">überfällig</span>}
              <span className="angabe">{ueberOrdner}</span>
            </>
          ) : (
            <span className="angabe">keines</span>
          )}
        </p>
        {d.herkunft && <p className="angabe">eingelesen aus {d.herkunft}</p>}

        {d.personendaten.length > 0 && (
          <ul className="personendaten" aria-label="Erkannte personenbezogene Daten">
            {d.personendaten.map((p) => (
              <li key={p.art} className={p.schwere === "normal" ? undefined : "schwer"}>
                {p.name} ({p.anzahl}×)
                {SCHWERE[p.schwere] && <span className="kennzeichen">{SCHWERE[p.schwere]}</span>}
                {p.beispiel && <code>{p.beispiel}</code>}
              </li>
            ))}
          </ul>
        )}
        {(d.kennzeichnung || d.duplikat !== null) && (
          <p className="angabe">
            {d.kennzeichnung && `Kennzeichnung im Dokument: ${stufenName(stufen, d.kennzeichnung)}`}
            {d.kennzeichnung && d.duplikat !== null && " · "}
            {d.duplikat !== null && <a href={`#duplikat-${d.duplikat}`}>Duplikatgruppe {d.duplikat}</a>}
          </p>
        )}
      </div>

      <div className="dokument-aktionen">
        <select
          aria-label={`Stufe für ${d.name}`}
          value={gewaehlt}
          onChange={(e) => setzeWahl(e.target.value)}
        >
          {stufen.map((s) => (
            <option key={s.kennung} value={s.kennung}>
              {s.name}
            </option>
          ))}
        </select>
        <button
          type="button"
          className="haupt"
          disabled={gesperrt || !gewaehlt || (d.status === "bestaetigt" && gewaehlt === d.stufe)}
          onClick={() => einstufen([d.pfad], gewaehlt)}
        >
          Bestätigen
        </button>
        {d.vorschlag && !(d.status === "bestaetigt" && d.stufe === d.vorschlag) && (
          <button type="button" disabled={gesperrt} onClick={() => einstufen([d.pfad], "vorschlag")}>
            Vorschlag übernehmen
          </button>
        )}
        {d.status === "bestaetigt" && (
          <button type="button" disabled={gesperrt} onClick={() => einstufen([d.pfad], null)}>
            Zurücknehmen
          </button>
        )}
        <Lenkungsaktionen
          name={d.name}
          freigegeben={eigen && !!d.freigegeben_von}
          pruefdatum={eigen ? d.pruefdatum : null}
          gesperrt={gesperrt}
          lenken={(aenderung) => lenken([d.pfad], aenderung)}
        />
      </div>
    </li>
  );
}

/** Dokumente des Berichts mit Filtern, Nachladen und den Aktionen zum Einstufen. */
export function Dokumentliste(props: {
  stufen: Stufe[];
  arten: Datenart[];
  ordner: string;
  pfad: string | null;
  setzePfad: (pfad: string | null) => void;
  stand: number;
  einstufen: Einstufen;
  lenken: Lenken;
  zeigeVorschau: (dokument: Berichtsdokument) => void;
}) {
  const { stufen, arten, ordner, pfad, setzePfad, stand, zeigeVorschau } = props;
  const [vorschlag, setzeVorschlag] = useState("");
  const [status, setzeStatus] = useState<Einstufungsstatus | "">("");
  const [nur, setzeNur] = useState<NurFilter | "">("");
  const [art, setzeArt] = useState("");
  const [dokumente, setzeDokumente] = useState<Berichtsdokument[]>([]);
  const [gesamt, setzeGesamt] = useState<number | null>(null);
  const [laedt, setzeLaedt] = useState(false);
  const [fehler, setzeFehler] = useState<string | null>(null);
  const [beschaeftigt, setzeBeschaeftigt] = useState(false);
  const [rueckfrage, setzeRueckfrage] = useState(false);
  const [auswahl, setzeAuswahl] = useState<ReadonlySet<string>>(new Set());

  const filter: Dokumentfilter = { ordner, pfad, vorschlag, status, art, nur };
  const schluessel = JSON.stringify(filter);
  const geladen = useRef({ schluessel: "", anzahl: 0 });

  useEffect(() => {
    // Gleicher Filter (nach einer Aktion): so viele neu laden, wie schon angezeigt werden.
    const gleich = geladen.current.schluessel === schluessel;
    const anzahl = gleich ? Math.min(HOECHSTENS, Math.max(SEITE, geladen.current.anzahl)) : SEITE;
    const abbruch = new AbortController();
    setzeLaedt(true);
    if (!gleich) setzeRueckfrage(false);
    holeBerichtsdokumente(filter, 0, anzahl, abbruch.signal)
      .then((daten) => {
        geladen.current = { schluessel, anzahl: daten.dokumente.length };
        setzeDokumente(daten.dokumente);
        // Ausgewählt bleibt nur, was noch angezeigt wird: Niemand entscheidet über Unsichtbares.
        const sichtbar = new Set(daten.dokumente.map((d) => d.pfad));
        setzeAuswahl((alt) => new Set([...alt].filter((p) => sichtbar.has(p))));
        setzeGesamt(daten.gesamt);
        setzeFehler(null);
        setzeLaedt(false);
      })
      .catch((f: Error) => {
        if (abbruch.signal.aborted) return;
        setzeFehler(f.message);
        setzeLaedt(false);
      });
    return () => abbruch.abort();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [schluessel, stand]);

  async function ladeWeitere() {
    setzeLaedt(true);
    try {
      const daten = await holeBerichtsdokumente(filter, dokumente.length, SEITE);
      if (geladen.current.schluessel !== schluessel) return;
      const alle = [...dokumente, ...daten.dokumente];
      geladen.current = { schluessel, anzahl: alle.length };
      setzeDokumente(alle);
      setzeGesamt(daten.gesamt);
      setzeFehler(null);
    } catch (f) {
      setzeFehler((f as Error).message);
    } finally {
      setzeLaedt(false);
    }
  }

  async function einstufen(pfade: string[], stufe: string | null | "vorschlag") {
    setzeBeschaeftigt(true);
    const meldung = await props.einstufen("datei", pfade, stufe);
    setzeFehler(meldung);
    setzeBeschaeftigt(false);
    setzeRueckfrage(false);
    return meldung;
  }

  async function lenken(pfade: string[], aenderung: Lenkungsaenderung) {
    setzeBeschaeftigt(true);
    const meldung = await props.lenken("datei", pfade, aenderung);
    setzeFehler(meldung);
    setzeBeschaeftigt(false);
    return meldung;
  }

  function waehle(pfad: string, ausgewaehlt: boolean) {
    setzeAuswahl((alt) => {
      const neu = new Set(alt);
      if (ausgewaehlt) neu.add(pfad);
      else neu.delete(pfad);
      return neu;
    });
  }

  /** Nach einer gelungenen Sammelaktion ist die Auswahl erledigt, nach einem Fehler bleibt sie stehen. */
  async function fuerAuswahl(aktion: Promise<string | null>) {
    if ((await aktion) === null) setzeAuswahl(new Set());
  }

  const gewaehlte = dokumente.filter((d) => auswahl.has(d.pfad));

  const offene = dokumente.filter((d) => d.status === "offen" && d.vorschlag);
  const gefiltert = !!(vorschlag || status || nur || art || pfad);

  function setzeZurueck() {
    setzeVorschlag("");
    setzeStatus("");
    setzeNur("");
    setzeArt("");
    setzePfad(null);
  }

  return (
    <div className="dokumentliste">
      <div className="filter" role="group" aria-label="Filter">
        <label className="feld">
          Vorschlag
          <select value={vorschlag} onChange={(e) => setzeVorschlag(e.target.value)}>
            <option value="">alle</option>
            {stufen.map((s) => (
              <option key={s.kennung} value={s.kennung}>
                {s.name}
              </option>
            ))}
          </select>
        </label>
        <label className="feld">
          Status
          <select value={status} onChange={(e) => setzeStatus(e.target.value as Einstufungsstatus | "")}>
            <option value="">alle</option>
            <option value="offen">offen</option>
            <option value="bestaetigt">bestätigt</option>
            <option value="geerbt">über Ordner bestätigt</option>
          </select>
        </label>
        <label className="feld">
          Nur
          <select value={nur} onChange={(e) => setzeNur(e.target.value as NurFilter | "")}>
            <option value="">alle Dokumente</option>
            <option value="abweichungen">mit Hinweisen</option>
            <option value="personendaten">mit personenbezogenen Daten</option>
            <option value="duplikate">Duplikate</option>
            <option value="fehler">nicht lesbar</option>
            <option value="ohne_freigabe">bestätigt, aber nicht freigegeben</option>
            <option value="pruefung_faellig">Prüfung fällig</option>
          </select>
        </label>
        <label className="feld">
          Art personenbezogener Daten
          <select value={art} onChange={(e) => setzeArt(e.target.value)}>
            <option value="">alle</option>
            {arten.map((a) => (
              <option key={a.art} value={a.art}>
                {a.name}
              </option>
            ))}
          </select>
        </label>
        {pfad && (
          <span className="ordnerfilter">
            Ordner: <strong>{pfad}</strong>
            <button type="button" className="still" onClick={() => setzePfad(null)}>
              Ordnerfilter aufheben
            </button>
          </span>
        )}
        {gefiltert && (
          <button type="button" onClick={setzeZurueck}>
            Filter zurücksetzen
          </button>
        )}
      </div>

      <div className="listenzeile">
        <span aria-live="polite">
          {gesamt === null
            ? "Lädt …"
            : `${dokumente.length} von ${mehrzahl(gesamt, "Dokument", "Dokumenten")} angezeigt`}
          {laedt && gesamt !== null && " · lädt …"}
        </span>
        <button
          type="button"
          disabled={dokumente.length === 0 || gewaehlte.length === dokumente.length}
          onClick={() => setzeAuswahl(new Set(dokumente.map((d) => d.pfad)))}
        >
          Alle angezeigten auswählen
        </button>
        {!rueckfrage && (
          <button
            type="button"
            disabled={offene.length === 0 || beschaeftigt}
            onClick={() => setzeRueckfrage(true)}
          >
            Vorschläge für alle angezeigten offenen Dokumente übernehmen
          </button>
        )}
      </div>

      {rueckfrage && (
        <div className="rueckfrage sammelfrage" role="alertdialog" aria-label="Vorschläge übernehmen">
          <p>
            Für {mehrzahl(offene.length, "offenes Dokument", "offene Dokumente")} den Vorschlag als
            bestätigte Stufe übernehmen? Sie bestätigen damit jede dieser Einstufungen selbst.
            {gesamt !== null && dokumente.length < gesamt && " Nicht geladene Dokumente bleiben unberührt."}
          </p>
          <button
            type="button"
            className="haupt"
            disabled={beschaeftigt || offene.length === 0}
            onClick={() => void einstufen(offene.map((d) => d.pfad), "vorschlag")}
          >
            Ja, {offene.length} übernehmen
          </button>
          <button type="button" onClick={() => setzeRueckfrage(false)}>
            Abbrechen
          </button>
        </div>
      )}

      {gewaehlte.length > 0 && (
        <Auswahlleiste
          dokumente={gewaehlte}
          stufen={stufen}
          gesperrt={beschaeftigt}
          einstufen={(pfade, stufe) => void fuerAuswahl(einstufen(pfade, stufe))}
          lenken={(pfade, aenderung) => void fuerAuswahl(lenken(pfade, aenderung))}
          hebeAuf={() => setzeAuswahl(new Set())}
        />
      )}

      {fehler && (
        <p className="meldung fehler" role="alert">
          {fehler}
        </p>
      )}

      {gesamt === 0 && <p className="leer-hinweis">Keine Dokumente zu diesen Filtern.</p>}

      <ul className="gruppenliste">
        {dokumente.map((d) => (
          <Dokument
            key={d.pfad}
            dokument={d}
            stufen={stufen}
            gesperrt={beschaeftigt}
            ausgewaehlt={auswahl.has(d.pfad)}
            waehle={(ausgewaehlt) => waehle(d.pfad, ausgewaehlt)}
            einstufen={(pfade, stufe) => void einstufen(pfade, stufe)}
            lenken={(pfade, aenderung) => void lenken(pfade, aenderung)}
            zeigeVorschau={zeigeVorschau}
          />
        ))}
      </ul>

      {gesamt !== null && dokumente.length < gesamt && (
        <button type="button" disabled={laedt} onClick={() => void ladeWeitere()}>
          Weitere laden
        </button>
      )}
    </div>
  );
}

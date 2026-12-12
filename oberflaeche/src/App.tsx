import { useCallback, useEffect, useRef, useState, type FormEvent, type KeyboardEvent } from "react";
import { ABGEMELDET, holeStand, meldeAb, suche } from "./api";
import { Antwort } from "./Antwort";
import { Bericht } from "./Bericht";
import { Verwaltung } from "./Verwaltung";
import { mehrzahl, statusText } from "./hilfen";
import { Ordnerlade } from "./Ordnerlade";
import { Trefferliste } from "./Trefferliste";
import type { Antwortquelle, Modus, Stand, Suchantwort, Treffer } from "./typen";
import { Vorschau } from "./Vorschau";
import { useIch } from "./zugang";

const ABFRAGE_MS = 1500;
const ENTPRELLUNG_MS = 350;

const SUCHARTEN: { modus: Modus; name: string; hilfe: string }[] = [
  { modus: "hybrid", name: "Kombiniert", hilfe: "Wortlaut und Bedeutung zusammen" },
  { modus: "volltext", name: "Wortlaut", hilfe: "Findet nur Dokumente, in denen die Suchwörter stehen" },
  { modus: "vektor", name: "Bedeutung", hilfe: "Findet auch anders formulierte Stellen" },
];

type Ansicht = "suche" | "bericht" | "verwaltung";

const ANSICHTEN: { ansicht: Ansicht; name: string; hilfe: string }[] = [
  { ansicht: "suche", name: "Suche", hilfe: "In den Dokumenten suchen" },
  { ansicht: "bericht", name: "Bericht", hilfe: "Klassifizierung, personenbezogene Daten und Duplikate" },
  { ansicht: "verwaltung", name: "Verwaltung", hilfe: "Stand der Windows-Rechte und Protokoll der Zugriffe" },
];

const BEISPIELE = [
  "Kündigungsfrist Mietvertrag",
  "Was hat die Wartung der Heizung gekostet?",
  "Rechnung März 2024",
];

export function App() {
  const ich = useIch();
  // Im Firmenbetrieb verwalten nur Verwalter Ordner und Bericht. Alle anderen suchen.
  const darfVerwalten = !ich.firmenbetrieb || ich.verwalter;
  const [ansicht, setzeAnsicht] = useState<Ansicht>("suche");
  const [stand, setzeStand] = useState<Stand | null>(null);
  const [dienstWeg, setzeDienstWeg] = useState(false);
  const [eingabe, setzeEingabe] = useState("");
  const [frage, setzeFrage] = useState(""); // entprellte, wirklich gesuchte Frage
  const [modus, setzeModus] = useState<Modus>("hybrid");
  const [antwort, setzeAntwort] = useState<Suchantwort | null>(null);
  const [suchfehler, setzeSuchfehler] = useState<string | null>(null);
  const [sucht, setzeSucht] = useState(false);
  const [gewaehlt, setzeGewaehlt] = useState<string | null>(null); // Indexpfad
  // Quelle aus der Antwort des Assistenten, die gerade in der Vorschau steht
  const [quelle, setzeQuelle] = useState<Treffer | null>(null);
  const [ladeOffen, setzeLadeOffen] = useState(false);
  const [wahlOffen, setzeWahlOffen] = useState(false);
  const suchfeld = useRef<HTMLInputElement>(null);

  // --- Stand laufend abfragen ---------------------------------------------
  const ladeStand = useCallback(async () => {
    try {
      setzeStand(await holeStand());
      setzeDienstWeg(false);
    } catch {
      setzeDienstWeg(true);
    }
  }, []);

  useEffect(() => {
    void ladeStand();
    const takt = window.setInterval(() => void ladeStand(), ABFRAGE_MS);
    return () => window.clearInterval(takt);
  }, [ladeStand]);

  // --- Suche -----------------------------------------------------------------
  useEffect(() => {
    const zeit = window.setTimeout(() => setzeFrage(eingabe.trim()), ENTPRELLUNG_MS);
    return () => window.clearTimeout(zeit);
  }, [eingabe]);

  const abschnitte = stand?.index.abschnitte ?? null;
  const letzteSuche = useRef("");
  useEffect(() => {
    setzeQuelle(null);
    if (!frage) {
      setzeAntwort(null);
      setzeSuchfehler(null);
      setzeSucht(false);
      letzteSuche.current = "";
      return;
    }
    // Ändert sich nur der Index, werden die Treffer still neu geladen.
    const schluessel = `${modus}\n${frage}`;
    const still = letzteSuche.current === schluessel;
    letzteSuche.current = schluessel;
    const abbruch = new AbortController();
    if (!still) setzeSucht(true);
    suche(frage, modus, abbruch.signal)
      .then((daten) => {
        setzeAntwort(daten);
        setzeSuchfehler(null);
        setzeSucht(false);
        setzeGewaehlt((bisher) =>
          still && daten.treffer.some((t) => t.pfad === bisher)
            ? bisher
            : (daten.treffer[0]?.pfad ?? null),
        );
      })
      .catch((f: Error) => {
        if (abbruch.signal.aborted) return;
        setzeSucht(false);
        if (!still) {
          setzeAntwort(null);
          setzeSuchfehler(f.message);
        }
      });
    return () => abbruch.abort();
  }, [frage, modus, abschnitte]);

  function sucheSofort(ereignis: FormEvent) {
    ereignis.preventDefault();
    setzeFrage(eingabe.trim());
  }

  // --- Tastatur ----------------------------------------------------------------
  const treffer = antwort?.treffer ?? [];
  const nummer = Math.max(0, treffer.findIndex((t) => t.pfad === gewaehlt));
  const aktuell = quelle ?? treffer[nummer];

  function zeigeQuelle(q: Antwortquelle) {
    const bekannt = treffer.find((t) => t.pfad === q.pfad);
    if (bekannt) setzeGewaehlt(q.pfad);
    // Die Vorschau springt zur belegten Stelle, auch wenn die Trefferliste eine andere zeigt.
    setzeQuelle({
      ...(bekannt ?? {
        ordner: q.pfad.split("/")[0], rel_pfad: q.pfad.split("/").slice(1).join("/"), art: "",
        seiten: 0, ausschnitt: q.auszug, marken: [], quellen: {}, groesse: 0, geaendert: 0,
        textquelle: "text" as const,
      }),
      pfad: q.pfad, name: q.name, seite: q.seite, seitenwort: q.seitenwort, abschnitt_id: q.abschnitt_id,
    });
  }

  function tasteImHauptbereich(ereignis: KeyboardEvent) {
    if (ansicht !== "suche" || ladeOffen || treffer.length === 0) return;
    if (ereignis.key !== "ArrowDown" && ereignis.key !== "ArrowUp") return;
    const ziel = ereignis.target as HTMLElement;
    // In der Vorschau bleiben die Pfeiltasten beim Text (Rollen).
    if (ziel.closest(".vorschau")) return;
    ereignis.preventDefault();
    const neu = Math.min(treffer.length - 1, Math.max(0, nummer + (ereignis.key === "ArrowDown" ? 1 : -1)));
    setzeQuelle(null);
    setzeGewaehlt(treffer[neu].pfad);
  }

  useEffect(() => {
    if (!ladeOffen) return;
    const hoere = (ereignis: globalThis.KeyboardEvent) => {
      if (ereignis.key === "Escape") schliesseLade();
    };
    window.addEventListener("keydown", hoere);
    return () => window.removeEventListener("keydown", hoere);
  }, [ladeOffen]);

  function oeffneLade(mitWahl: boolean) {
    setzeWahlOffen(mitWahl);
    setzeLadeOffen(true);
  }

  function schliesseLade() {
    setzeLadeOffen(false);
    setzeWahlOffen(false);
    suchfeld.current?.focus();
  }

  const arbeit = stand?.arbeit;
  const arbeitet = !!arbeit && arbeit.zustand !== "ruht";
  const keinOrdner = darfVerwalten && !!stand && stand.ordner.length === 0;

  async function abmelden() {
    try {
      await meldeAb();
    } finally {
      window.dispatchEvent(new Event(ABGEMELDET));
    }
  }

  return (
    <div className="seite" onKeyDown={tasteImHauptbereich}>
      <header className="kopf">
        <div className="marke" aria-label="docnode">
          docnode
        </div>
        <div className="suchart ansichtwahl" role="radiogroup" aria-label="Bereich" hidden={!darfVerwalten}>
          {ANSICHTEN.filter((a) => a.ansicht !== "verwaltung" || ich.firmenbetrieb).map((a) => (
            <button
              key={a.ansicht}
              type="button"
              role="radio"
              aria-checked={ansicht === a.ansicht}
              title={a.hilfe}
              onClick={() => setzeAnsicht(a.ansicht)}
            >
              {a.name}
            </button>
          ))}
        </div>
        {ansicht !== "suche" && <div className="kopf-luecke" />}
        <form className="suche" role="search" onSubmit={sucheSofort} hidden={ansicht !== "suche"}>
          <input
            ref={suchfeld}
            type="search"
            aria-label="Suche in den Dokumenten"
            placeholder="Wonach suchen Sie?"
            value={eingabe}
            autoFocus
            spellCheck={false}
            autoComplete="off"
            onChange={(e) => setzeEingabe(e.target.value)}
          />
          <div className="suchart" role="radiogroup" aria-label="Suchart">
            {SUCHARTEN.map((art) => (
              <button
                key={art.modus}
                type="button"
                role="radio"
                aria-checked={modus === art.modus}
                title={art.hilfe}
                onClick={() => setzeModus(art.modus)}
              >
                {art.name}
              </button>
            ))}
          </div>
        </form>
        {darfVerwalten && (
          <button
            type="button"
            className={arbeitet ? "statusknopf arbeitet" : "statusknopf"}
            aria-haspopup="dialog"
            title="Ordner und Zustand anzeigen"
            onClick={() => oeffneLade(false)}
          >
            <span className="statuspunkt" aria-hidden="true" />
            {statusText(stand)}
          </button>
        )}
        {ich.firmenbetrieb && (
          <div className="konto">
            <span className="konto-name" title={ich.verwalter ? "Verwalter" : "Angemeldet"}>
              {ich.name}
            </span>
            <button type="button" onClick={() => void abmelden()}>
              Abmelden
            </button>
          </div>
        )}
      </header>

      {arbeitet && arbeit && (
        <div className="fortschritt" role="status">
          <progress
            max={arbeit.gesamt > 0 ? arbeit.gesamt : undefined}
            value={arbeit.zustand === "indexiert" && arbeit.gesamt > 0 ? arbeit.erledigt : undefined}
            aria-label="Fortschritt"
          />
          <span className="fortschritt-text">
            {arbeit.zustand === "prueft"
              ? `Prüft ${arbeit.ordner ?? "Ordner"} auf Änderungen …`
              : `${arbeit.erledigt} von ${arbeit.gesamt}`}
            {arbeit.zustand === "indexiert" && arbeit.datei && (
              <span className="fortschritt-datei"> · {arbeit.datei}</span>
            )}
          </span>
        </div>
      )}

      {dienstWeg && (
        <div className="dienst-weg" role="alert">
          <strong>Der Dienst antwortet nicht.</strong> Läuft <code>docnode dienst</code> noch? Die
          Seite verbindet sich von selbst wieder.
        </div>
      )}

      <main className="haupt">
        {ansicht === "verwaltung" ? (
          <Verwaltung />
        ) : keinOrdner ? (
          <div className="leerzustand">
            <h1>Noch kein Ordner gewählt</h1>
            <p>
              Wählen Sie einen Ordner mit Dokumenten. docnode liest PDFs, Office-Dateien, Scans
              und Fotos und macht sie durchsuchbar.
            </p>
            <button type="button" className="haupt gross" onClick={() => oeffneLade(true)}>
              Ordner hinzufügen
            </button>
            <p className="zusage">Quellordner werden nur gelesen. Nichts verlässt diesen Rechner.</p>
          </div>
        ) : ansicht === "bericht" ? (
          <Bericht quellordner={stand?.ordner ?? []} />
        ) : !frage ? (
          <div className="leerzustand">
            <h1>Suchen Sie in Ihren Dokumenten</h1>
            <p>
              Stichwörter oder eine ganze Frage. Die Suche findet auch Stellen, die anders
              formuliert sind.
            </p>
            <ul className="beispiele">
              {BEISPIELE.map((beispiel) => (
                <li key={beispiel}>
                  <button
                    type="button"
                    onClick={() => {
                      setzeEingabe(beispiel);
                      setzeFrage(beispiel);
                    }}
                  >
                    {beispiel}
                  </button>
                </li>
              ))}
            </ul>
          </div>
        ) : (
          <div className="ergebnis">
            <div className="spalte-treffer">
              <div className="trefferzeile" aria-live="polite">
                {sucht
                  ? "Sucht …"
                  : antwort
                    ? `${mehrzahl(treffer.length, "Treffer", "Treffer")} · ${antwort.dauer_ms} ms`
                    : ""}
              </div>
              {stand?.assistent && stand.assistent.ort !== "aus" && (
                <Antwort frage={frage} assistent={stand.assistent} waehle={zeigeQuelle} />
              )}
              {antwort?.hinweis && <p className="meldung hinweis">{antwort.hinweis}</p>}
              {suchfehler && (
                <p className="meldung fehler" role="alert">
                  {suchfehler}
                </p>
              )}
              {antwort && treffer.length === 0 && !sucht && (
                <div className="keine-treffer">
                  <p>
                    <strong>Keine Treffer.</strong>
                  </p>
                  <p>
                    Versuchen Sie andere Wörter
                    {modus === "volltext" ? " oder die Suchart „Kombiniert“" : ""}.
                    {arbeitet && " Der Index wird gerade noch aufgebaut."}
                  </p>
                </div>
              )}
              <Trefferliste
                treffer={treffer}
                gewaehlt={nummer}
                waehle={(n) => {
                  setzeQuelle(null);
                  setzeGewaehlt(treffer[n].pfad);
                }}
              />
            </div>
            <div className="spalte-vorschau">
              {aktuell ? (
                <Vorschau treffer={aktuell} frage={antwort?.frage ?? frage} />
              ) : (
                <div className="vorschau-leer" />
              )}
            </div>
          </div>
        )}
      </main>

      {ladeOffen && (
        <Ordnerlade
          stand={stand}
          wahlOffen={wahlOffen}
          setzeWahlOffen={setzeWahlOffen}
          schliessen={schliesseLade}
          aktualisiere={() => void ladeStand()}
        />
      )}
    </div>
  );
}

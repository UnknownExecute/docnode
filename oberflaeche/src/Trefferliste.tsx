import { useEffect, useRef } from "react";
import { formatiereDatum, ordnerAnzeige, seitenangabe } from "./hilfen";
import { Markiert } from "./Markiert";
import type { Treffer } from "./typen";

export function Trefferliste(props: {
  treffer: Treffer[];
  gewaehlt: number;
  waehle: (nummer: number) => void;
}) {
  const aktiv = useRef<HTMLLIElement>(null);
  useEffect(() => {
    aktiv.current?.scrollIntoView?.({ block: "nearest" });
  }, [props.gewaehlt]);

  return (
    <ol className="trefferliste" aria-label="Treffer">
      {props.treffer.map((t, nummer) => {
        const gewaehlt = nummer === props.gewaehlt;
        const seite = seitenangabe(t.seitenwort, t.seite);
        return (
          <li key={t.pfad} ref={gewaehlt ? aktiv : undefined}>
            <button
              type="button"
              className={gewaehlt ? "treffer gewaehlt" : "treffer"}
              aria-current={gewaehlt ? "true" : undefined}
              onClick={() => props.waehle(nummer)}
            >
              <span className="treffer-kopf">
                <span className="treffer-name">{t.name}</span>
                {seite && <span className="treffer-seite">{seite}</span>}
              </span>
              <span className="treffer-pfad">{ordnerAnzeige(t.pfad)}</span>
              <span className="treffer-ausschnitt">
                <Markiert text={t.ausschnitt} marken={t.marken} />
              </span>
              <span className="treffer-fuss">
                <span className="kennzeichen">{t.art.toUpperCase()}</span>
                {t.textquelle !== "text" && (
                  <span className="kennzeichen" title="Text per Texterkennung gelesen">
                    OCR
                  </span>
                )}
                {t.quellen.volltext === undefined && (
                  <span
                    className="kennzeichen sanft"
                    title="Die Suchwörter kommen nicht wörtlich vor, der Treffer passt dem Sinn nach"
                  >
                    nur Bedeutung
                  </span>
                )}
                <span className="treffer-datum">{formatiereDatum(t.geaendert)}</span>
              </span>
            </button>
          </li>
        );
      })}
    </ol>
  );
}

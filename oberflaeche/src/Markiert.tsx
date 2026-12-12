import type { Ref } from "react";
import { zerlege } from "./hilfen";
import type { Bereich } from "./typen";

/** Text mit hervorgehobenen Suchwörtern und (optional) hinterlegter Fundstelle. */
export function Markiert(props: {
  text: string;
  marken: Bereich[];
  fundstelle?: Bereich | null;
  fundstelleRef?: Ref<HTMLSpanElement>;
}) {
  const stuecke = zerlege(props.text, props.fundstelle ?? null, props.marken);
  // Reicht die Fundstelle über mehr als die halbe Seite, sagt die Hinterlegung nichts mehr aus.
  const stelle = props.fundstelle;
  const hinterlegen = !!stelle && stelle[1] - stelle[0] <= props.text.length / 2;
  // Gescrollt wird zum ersten Suchwort in der Fundstelle, sonst zu ihrem Anfang.
  let ziel = stuecke.findIndex((s) => s.inFundstelle && s.marke);
  if (ziel < 0) ziel = stuecke.findIndex((s) => s.inFundstelle);
  return (
    <>
      {stuecke.map((stueck, i) => {
        const inhalt = stueck.marke ? <mark>{stueck.text}</mark> : stueck.text;
        const ref = i === ziel ? props.fundstelleRef : undefined;
        if (!stueck.inFundstelle) return <span key={i}>{inhalt}</span>;
        return (
          <span key={i} ref={ref} className={hinterlegen ? "fundstelle" : undefined}>
            {inhalt}
          </span>
        );
      })}
    </>
  );
}

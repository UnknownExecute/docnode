import { render } from "@testing-library/react";
import { describe, expect, it } from "vitest";
import { Markiert } from "./Markiert";

describe("Markiert", () => {
  it("hinterlegt eine kurze Fundstelle", () => {
    const { container } = render(
      <Markiert text={"a".repeat(100)} marken={[[12, 14]]} fundstelle={[10, 30]} />,
    );
    expect(container.querySelectorAll(".fundstelle").length).toBeGreaterThan(0);
    expect(container.querySelector("mark")?.textContent).toBe("aa");
  });

  it("hinterlegt nichts, wenn die Fundstelle fast die ganze Seite ist", () => {
    const { container } = render(
      <Markiert text={"a".repeat(100)} marken={[[12, 14]]} fundstelle={[0, 90]} />,
    );
    expect(container.querySelectorAll(".fundstelle").length).toBe(0);
    expect(container.querySelector("mark")).not.toBeNull();
  });
});

import { describe, expect, it } from "vitest";
import indexHtml from "../../index.html?raw";
import topBar from "../components/AppTopBar.vue?raw";

describe("Yb application branding", () => {
  it("uses the same approved icon in favicon, touch icon and product header", () => {
    expect(indexHtml).toContain('href="/app-icon.ico"');
    expect(indexHtml).toContain('href="/app-icon.png"');
    expect(topBar).toContain('src="/app-icon.png"');
    expect(indexHtml).not.toContain("/icon.jpeg");
    expect(topBar).not.toContain("/icon.jpeg");
    expect(topBar).toContain("object-fit: contain");
  });

});

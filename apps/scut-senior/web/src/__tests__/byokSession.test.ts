import { describe, expect, it } from "vitest";
import { canManageByokCredentials } from "../byokSession";

describe("canManageByokCredentials", () => {
  it("只允许真实 GitHub 身份管理 BYOK", () => {
    expect(canManageByokCredentials({ auth_mode: "github_oauth" })).toBe(true);
    expect(canManageByokCredentials(null)).toBe(false);
  });
});

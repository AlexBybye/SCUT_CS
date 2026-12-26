import type { AuthUser } from "./contracts";

export function canManageByokCredentials(
  user: Pick<AuthUser, "auth_mode"> | null | undefined,
): boolean {
  return Boolean(user?.auth_mode === "github_oauth");
}

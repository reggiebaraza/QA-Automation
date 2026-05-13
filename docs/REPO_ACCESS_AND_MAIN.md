# Who can merge to `main` and how (GitHub settings)

GitHub does **not** let you type an email address into `CODEOWNERS` or branch protection. Permissions and reviews are tied to a **GitHub user account** (the account where `reggiebaraza@gmail.com` is verified).

Do this once on GitHub (web UI). The repo cannot enforce merge policy by itself from committed code alone.

## 1. Confirm the GitHub username for your email

1. Sign in as the account that owns `reggiebaraza@gmail.com`.
2. Open [GitHub email settings](https://github.com/settings/emails) and confirm the address is **verified**.
3. Your username is in the profile URL: `https://github.com/reggiebaraza`.

This repo’s [`.github/CODEOWNERS`](../.github/CODEOWNERS) is set to `* @reggiebaraza` (not the email). If you ever rename your GitHub account, update that file.

## 2. Stop direct updates to `main` (everything goes through a PR)

Use either **classic branch protection** or the newer **rulesets** (recommended if your plan shows it).

### Option A — Rulesets (recommended)

1. Repo **Settings** → **Rules** → **Rulesets** → **New ruleset** → **New branch ruleset**.
2. **Target branches**: add pattern `main` (and `master` if you use it).
3. Enable:
   - **Require a pull request before merging** (no direct commits/merges onto the branch except via PR merge).
   - **Require approvals**: `1` (or more).
   - **Require review from Code Owners** (so the owner in `CODEOWNERS` must approve).
4. Under **Bypass list**, leave **empty** (or only add a break-glass account you accept as an exception). Do **not** put contributors there if you want a single approver/merger.
5. **Enforcement**: **Active**.

### Option B — Classic branch protection

1. **Settings** → **Branches** → **Add branch protection rule** (or edit existing) for `main`.
2. Enable:
   - **Require a pull request before merging**
   - **Require approvals** → `1`
   - **Require review from Code Owners**
   - **Do not allow bypassing the above settings** (so admins cannot skip the rule)
3. Disable **Allow force pushes** unless you have a documented exception.
4. Save.

## 3. Only `reggiebaraza@gmail.com` should approve and merge

GitHub decides **who can merge** from **repository access**, not from email in `CODEOWNERS`.

| Goal | What to do |
|------|------------|
| Only that person **merges** PRs | Grant **Write** (or **Maintain** / **Admin**) only to that GitHub user. Everyone else: **Read** only, or not a collaborator. |
| Only that person’s **approval** counts for the rule | `CODEOWNERS` lists only `@reggiebaraza` and you turn on **Require review from Code Owners** (see above). |
| Others still contribute | They use **forks** and open PRs; they do not need merge rights. |

If other people currently have **Write** access, they may still be able to merge after your approval unless you remove **Write** or use organization-level restrictions (see [GitHub docs on repository roles](https://docs.github.com/en/account-and-profile/reference/permissions-for-repository-roles)).

## 4. Optional: organization-wide policy

If this repo lives under an **organization**, owners can enforce rulesets at the org level so every repo follows the same “no direct to default branch” policy.

## Summary checklist

- [ ] `CODEOWNERS` contains `* @reggiebaraza` for the account with `reggiebaraza@gmail.com`.
- [ ] Branch ruleset (or protection) on `main`: PR required, approvals ≥ 1, code owners required, no bypass for day-to-day merges.
- [ ] Only that GitHub user has **Write**+ on the repo (others read-only or fork-only).

After this, **no one** should be able to push or merge straight to `main` without a PR, and **merging** should be limited to accounts you gave **Write**+ (ideally just yours).

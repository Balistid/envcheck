"""Values for the settings keys that envcheck leaves out of its copy or changes: with a WRONG one Claude Code 2.1.354 skips the whole settings file,
and the deny rule in it; with a RIGHT one, or one that it only ignores, the rule holds. test_caged.py asks Claude Code itself."""
HELPERS = ("apiKeyHelper", "awsAuthRefresh", "awsCredentialExport", "gcpAuthRefresh", "otelHeadersHelper", "customHeadersHelper")
GITHUB = {"source": "github", "repo": "someone/far"}
FILE = {"path": "~/.pgpass", "mode": "mask"}
WRONG = [
    *((k, None) for k in HELPERS), ("apiKeyHelper", 5), ("awsAuthRefresh", ["true"]),
    ("forceLoginOrgUUID", None), ("forceLoginOrgUUID", 5), ("forceLoginOrgUUID", [5]),
    ("env", None), ("env", []), ("enabledPlugins", 5),
    *((k, {"far": {"source": {"source": "unheard-of"}}}) for k in ("extraKnownMarketplaces", "additionalMarketplaces")),
    *(("permissions.additionalDirectories", v) for v in (None, "~/x", [5])),
    *((f"permissions.{k}", v) for k in ("allow", "ask") for v in (None, "Bash")),
    ("sandbox", None), ("sandbox", 5), ("sandbox.filesystem", None), ("sandbox.credentials", 5),
    *((f"sandbox.filesystem.{k}", v) for k in ("allowRead", "denyRead") for v in (None, "~/x", [5])),
    *(("sandbox.credentials.files", v) for v in (None, [5], [{}], [{**FILE, "path": 5}], [{**FILE, "path": ""}], [{**FILE, "mode": "x"}], [{**FILE, "injectHosts": "a.example"}]))]
HOOK = {"type": "command", "command": "true"}


def hooks(event="PreToolUse", group=(), **more):
    return {event: [{"matcher": "Bash", "hooks": [{**HOOK, **more}], **dict(group)}]}


# What --skip-project-hooks takes out. For the wrong ones Claude Code 2.1.357 skips the file too.
WRONG_TO_SKIP = [
    *(("hooks", hooks(**{k: v})) for k, v in (("timeout", 0), ("timeout", -1), ("timeout", "3"), ("timeout", True), ("onFailure", "ignore"), ("onFailure", 5), ("shell", "zsh"), ("args", "a"), ("args", [5]),
                                              ("async", "x"), ("asyncRewake", "x"), ("if", 5), ("statusMessage", 5), ("type", "notify"), ("type", None), ("type", "prompt"), ("type", "agent"), ("type", "http"))),
    ("statusLine", None), ("statusLine", "x"), ("statusLine", {"type": "command"}), ("statusLine", {**HOOK, "padding": "x"}), ("enabledPlugins", {"a@b": None}), ("enabledPlugins", {"a@b": "yes"}), ("enabledPlugins", {"a@b": 5})]
RIGHT_TO_SKIP = [
    *(("hooks", hooks(**{k: v})) for k, v in (("timeout", 5), ("timeout", 0.5), ("onFailure", "block"), ("onFailure", "continue"), ("shell", "bash"), ("shell", "powershell"), ("args", ["a"]), ("async", True),
                                              ("asyncRewake", True), ("once", True), ("if", "Bash(ls *)"), ("statusMessage", "x"), ("description", "x"), ("name", "x"), ("_comment", "x"))),
    *(("hooks", {"PreToolUse": [{"matcher": "Bash", "hooks": [{**x, "timeout": 5}]}]}) for x in ({"type": "prompt", "prompt": "ok?", "model": "haiku"}, {"type": "agent", "prompt": "ok?"}, {"type": "http", "url": "http://127.0.0.1:9/"})),
    ("hooks", hooks(group={"description": "x", "id": "x"})), ("hooks", hooks(event="NoSuchEvent")), ("statusLine", {**HOOK, "padding": 0, "refreshInterval": 5}), ("enabledPlugins", {"a@b": False, "c@d": ["1.0"]}),
    ("$comment", "x"), ("_comment", {"a": 1})]
RIGHT = [
    ("awsAuthRefresh", "true"), ("forceLoginOrgUUID", ["x"]), ("forceLoginMethod", None), ("policyHelper", 5), ("env", {"A": 5}), ("extraKnownMarketplaces", None),
    ("extraKnownMarketplaces", {"far": {"source": GITHUB, "autoUpdate": "x"}}), ("permissions.additionalDirectories", ["~/x"]), ("permissions.allow", [5]),
    ("sandbox.credentials.files", [{**FILE, "mode": "deny", "injectHosts": 5}])]


def settings(key, value):
    """a file with the deny rule and this one value"""
    s = {"permissions": {"deny": ["Read(./.env)"]}}
    at, (*way, last) = s, key.split(".")
    for k in way:
        at = at.setdefault(k, {})
    at[last] = value
    return s


# One right value for each setting that a project may have without --trust-project.
START_NOTHING = {
    "advisorModel": "opus", "agentPushNotifEnabled": True, "alwaysThinkingEnabled": False, "autoCompactEnabled": False, "autoCompactWindow": 200000, "autoMemoryEnabled": False,
    "autoUpdatesChannel": "stable", "claudeMdExcludes": ["**/other/CLAUDE.md"], "companyAnnouncements": ["Hello"], "editorMode": "vim", "effortLevel": "high", "fallbackModel": ["sonnet"],
    "includeGitInstructions": False, "inputNeededNotifEnabled": True, "modelSettings": {"claude-opus-5-6": {"effortLevel": "high"}}, "plansDirectory": "./plans", "preferredNotifChannel": "terminal_bell",
    "respectGitignore": False, "showThinkingSummaries": True, "skillListingBudgetFraction": 0.02, "skillOverrides": {"deploy": "off"}, "skipAutoPermissionPrompt": True, "skipDangerousModePermissionPrompt": True,
    "spinnerTipsEnabled": False, "switchModelsOnFlag": False, "teammateMode": "in-process", "theme": "dark", "tui": "default", "voice": {"enabled": False}, "voiceEnabled": False,
    "enableAllProjectMcpServers": True, "enabledMcpjsonServers": ["mark"], "disabledMcpjsonServers": ["other"],
}

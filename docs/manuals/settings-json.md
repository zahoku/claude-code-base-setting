---
title: settings.json
---

# `~/.claude/settings.json`

내 글로벌 설정. permissions allowlist · deny · PreCompact hook · 마켓플레이스 + 플러그인.

## 전체 구조

```json
{
  "$schema": "https://json.schemastore.org/claude-code-settings.json",
  "permissions": {
    "allow": [ /* 도구·명령 화이트리스트 */ ],
    "deny":  [ /* 절대 금지 */ ],
    "defaultMode": "auto"
  },
  "hooks": {
    "PreCompact": [ /* knowledge vault 점검 알림 */ ]
  },
  "extraKnownMarketplaces": { /* 외부 마켓플레이스 */ },
  "enabledPlugins": { /* 활성 플러그인 */ },
  "skipAutoPermissionPrompt": true
}
```

## `permissions.allow` — 사전 허락 도구

기본 IDE/조회 도구는 모두 허락:
- `Read`, `Glob`, `Grep` (Claude 내부 도구)
- 읽기·조회 명령: `ls`, `pwd`, `cat`, `head`, `tail`, `wc`, `file`, `which`, `whereis`, `env`, `printenv`, `date`, `uname`, `whoami`, `uptime`, `df`, `du`, `ps`
- 텍스트 처리: `jq`, `awk`, `sed`, `sort`, `uniq`, `xargs`, `tree`, `find`, `grep`, `rg`, `diff`
- git 조회: `git status*`, `git log*`, `git diff*`, `git show*`, `git branch*`, `git remote*`, `git fetch*`, `git blame*`, `git rev-parse*`, `git ls-files*`, `git config --get*`, `git config --list*`, `git stash list*`, `git stash show*`
- git 쓰기: `git add*`, `git commit*`, `git checkout -b *`, `git switch *`, `git stash*`, `git pull*`, `git merge*`, `git rebase*`, `git tag*`, `git cherry-pick*`, `git revert*`, `git restore*`, `git reflog*`, `git worktree*`, `git push`, `git push origin*`

패키지·런타임:
- `npm`, `pnpm`, `yarn`, `bun`, `npx`, `bunx`, `pnpx`
- `pip`, `pip3`, `uv`, `poetry`, `pipx`
- `make`, `cmake`, `cargo`, `rustc`, `go`, `node`, `python`, `python3`, `deno`, `ruby`, `java`, `javac`, `mvn`, `gradle`, `./gradlew`

파일 조작:
- `mkdir`, `touch`, `mv`, `cp`, `ln`, `chmod`

네트워크·HTTP:
- `gh`, `curl`, `wget`, `http`, `httpie`
- `ssh`, `scp`, `rsync`, `sftp`
- `dig`, `nslookup`, `host`, `whois`, `ping`, `traceroute`, `netstat`, `lsof`, `ss`, `ifconfig`, `ip`, `nc`

컨테이너·인프라:
- `docker`, `docker-compose`, `podman`, `podman-compose`
- `kubectl`, `helm`, `minikube`, `kind`, `k9s`
- `terraform plan*`, `terraform validate*`, `terraform init*`, `terraform fmt*`, `terraform show*`, `terraform output*`, `terraform state list*`, `terraform version*`
- `ansible`, `ansible-playbook`

DB:
- `psql`, `mysql`, `mongosh`, `mongo`, `redis-cli`, `sqlite3`
- `pg_dump*`, `mysqldump*`

압축·해시:
- `tar`, `gzip`, `gunzip`, `zip`, `unzip`, `bzip2`
- `openssl`, `base64`, `md5sum`, `sha256sum`, `sha1sum`, `xxd`, `hexdump`, `od`

모니터링·프로세스:
- `htop`, `btop`, `iostat`, `vmstat`, `free`, `top`
- `kill`, `killall`, `pkill`, `pgrep`

쉘:
- `bash`, `zsh`, `sh`

미디어:
- `ffmpeg`, `ffprobe`

MCP:
- `mcp__blender`

## `permissions.deny` — 절대 금지

```json
"deny": [
  "Bash(rm -rf /)",
  "Bash(rm -rf /*)",
  "Bash(rm -rf ~)",
  "Bash(rm -rf ~/*)",
  "Bash(rm -rf $HOME*)",
  "Bash(sudo rm *)",
  "Bash(git push --force*)",
  "Bash(git push -f *)",
  "Bash(git push * --force*)",
  "Bash(git push * -f *)",
  "Bash(git reset --hard*)",
  "Bash(mkfs.*)",
  "Bash(dd if=*of=/dev/*)",
  "Read(**/.ssh/id_*)",
  "Read(**/credentials)",
  "Read(**/.aws/credentials)",
  "Read(**/.kube/config)",
  "Read(**/id_rsa)",
  "Read(**/id_ed25519)",
  "Bash(rm -rf .git*)",
  "Bash(terraform destroy*)"
]
```

핵심: **시스템 파괴**, **민감 파일 읽기**, **force push / reset --hard**, **terraform destroy** 절대 안 됨.

## `permissions.defaultMode: "auto"`

새 permission 결정 시 "auto" 모드. permission rules가 트리거되면 dialog로 설명.

## `hooks.PreCompact` — knowledge vault 정리 알림

내가 설정한 유일한 hook. 컨텍스트 압축 직전 Claude에 시스템 메시지로 띄움:

```json
{
  "hooks": {
    "PreCompact": [
      {
        "matcher": "*",
        "hooks": [
          {
            "type": "command",
            "command": "echo '=== PreCompact 알림: knowledge/ vault 정리 점검 ===\\n\\n컨텍스트 압축 직전이다. 압축 후 이번 세션의 깊이 있는 학습 내용이 휘발되기 전에 점검:\\n\\n[저장 후보 신호]\\n- 사용자가 메커니즘·원리·이유 중심 질문을 했나 (왜? 어떻게? 원리가?)\\n- 한 주제에 3개 이상 follow-up이 있었나\\n- AI 답변이 어원·비유·메커니즘으로 200자 이상 깊이 갔나\\n- 사용자가 원래 작업에서 옆/아래로 퍼지는 흐름이었나\\n- 사용자 만족·이해 표현이 있었나\\n\\n[행동]\\n위 신호 중 2개 이상 해당하는 주제가 있으면 압축 전에 knowledge/{domain}/{category}/{topic}.md에 즉시 저장.\\n...'"
          }
        ]
      }
    ]
  }
}
```

**작동 원리**: compaction 시점에 stdout 메시지가 Claude의 next-turn 컨텍스트로 들어가 self-check를 유도. 결정적 차단이 아니라 **휴리스틱 reminder**.

자세한 [Hooks 동작](../features/hooks.md).

## 마켓플레이스 + 플러그인

```json
"extraKnownMarketplaces": {
  "claude-code-warp": {
    "source": {
      "source": "github",
      "repo": "warpdotdev/claude-code-warp"
    }
  }
},
"skipAutoPermissionPrompt": true,
"enabledPlugins": {
  "warp@claude-code-warp": true
}
```

- `warpdotdev/claude-code-warp` 마켓플레이스 등록
- 그 안의 `warp` 플러그인 활성

## 프로젝트 `.claude/settings.local.json`

이 프로젝트 (`claude-code-base-setting`) 로컬 설정. git 무시.

```json
{
  "permissions": {
    "allow": [
      "WebSearch",
      "Bash(gh api *)",
      "WebFetch(domain:kirill-markin.com)",
      "Skill(update-config)",
      "Bash(gh repo *)"
    ]
  }
}
```

이 프로젝트에서만 WebSearch, gh API 호출 등 추가 허락.

## 적용 우선순위

managed (조직) > 글로벌 (`~/.claude/settings.json`) > 프로젝트 (`.claude/settings.json`) > 로컬 (`.claude/settings.local.json`).

자세히는 [Claude Code permissions](https://code.claude.com/docs/en/permissions).

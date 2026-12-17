# bedrock-claude-agent-ex1

Claude Agent SDK を使ってみる練習。

参考:
[クイックスタート - Claude Code Docs](https://code.claude.com/docs/ja/agent-sdk/quickstart#python%EF%BC%88uv%EF%BC%89)

## デプロイメントプラットフォーム

ファーストパーティの Claude API のアカウントが無いので
Amazon Bedrock を使いました。
おそらく
[Amazon Bedrock の Claude (bedrock-mantle)](https://platform.claude.com/docs/ja/build-with-claude/claude-in-amazon-bedrock)
の方。

`.env.bedrock`参照。このプロジェクトでは`poe_tasks.toml`の先頭で読んでます。

## 実行

```sh
uv sync
aws login # または default プロファイルを使う、AWS_PROFILE で指定する等々
uv run poe ex1  # もしくは .venv をアクティベートして `poe ex1`
```

### 変更点

(レイアウト以外)

[オリジナル](https://code.claude.com/docs/ja/agent-sdk/quickstart#build-an-agent-that-finds-and-fixes-bugs)
からプロンプトを日本語に書き換えて、
`example/utils.py`をレビューして`dist/utils.py`へ修正版を出すようにしています。

`extra_args=`の`debug-file`で
`dist/ex1-debug.log`にログを出します。**追記されるので、ときどき削除すること。**

`~/.claude/settings`を読まないよう`setting_sources=[]`を明示しています。
これ書いても`/etc/claude-code/managed-settings.json`は見に行くみたい。

`<cwd>/.claude/settings.json`を読もうとするみたいので、
.env でなく、ここに設定書くのもありかも。

(この件は下に追記しました)

## 感想

どうも Agent SDK は、単純なフレームワークとかライブラリとかではなく、「ハーネス」のレベルであって、Claude Code 並みの機能があるみたい。

[クイックスタート](https://code.claude.com/docs/ja/agent-sdk/quickstart)にも

> TypeScript SDK と Python SDK の両方は、ネイティブ Claude Code バイナリをバンドルしている

って書いてある。

LangChain → LangGraph → Deep Agents
でいうなら Deep Agents クラス。

"Agent SDK はターミナルなしの Claude Code" という感じ。

## `settings.json`の件

Agent SDK はターミナルのない Claude Code なので
`settings.json`どころか hooks も`CLAUDE.md`も読む。

※ `AGENTS.md`も「`CLAUDE.md`が無ければ読む」はずだが未確認。

読む設定ファイルについて Claude.ai に作ってもらったのが以下。

---

CLI と同じくユーザー、プロジェクト、ローカルの設定や CLAUDE.md、`.claude/`のスキル・エージェント・コマンドが読み込まれます。クイックスタートのサンプルはこれを指定していません。 [code.claude.com](https://code.claude.com/docs/ja/agent-sdk/claude-code-features)

### 読むべき資料

1.  [SDK で Claude Code 機能を使用する](https://code.claude.com/docs/ja/agent-sdk/claude-code-features): どのファイルを読むか(本命)
2.  [Python リファレンス](https://code.claude.com/docs/en/agent-sdk/python)の「Settings precedence」: SDK での優先順位(英語版で確認)
3.  [Claude Code の設定](https://code.claude.com/docs/ja/settings): スコープと優先順位の全般

### どのファイルを読むか

| ソース      | 主なファイル                                                 |
| ----------- | ------------------------------------------------------------ |
| `"user"`    | `~/.claude/`の settings.json、CLAUDE.md、rules、skills など  |
| `"project"` | `<cwd>/.claude/settings.json`、CLAUDE.md、rules、skills など |
| `"local"`   | `.claude/settings.local.json`、CLAUDE.local.md               |

探索範囲はファイルの種類で違います。プロジェクトの`settings.json`は`<cwd>/.claude/`だけですが、CLAUDE.md は親ディレクトリも辿ります。`settings.local.json`は、git リポジトリ内ではルートから読まれることもあります。 [code.claude.com](https://code.claude.com/docs/ja/agent-sdk/claude-code-features)

### 優先順位(高い順)

1.  Managed(組織の管理ポリシー)
2.  コードで渡すオプション
3.  `.claude/settings.local.json`
4.  `.claude/settings.json`
5.  `~/.claude/settings.json`

`agents`や`allowed_tools`などのオプションはファイル設定より優先され、Managed はさらにその上です。ただし権限ルールは上書きではなく、ファイル側のルールに追加されます。
[claude-code.mintlify.app](https://claude-code.mintlify.app/en/agent-sdk/python), [code.claude.com](https://code.claude.com/docs/en/agent-sdk/python)

CLAUDE.md にはこの順位は当てはまりません。全部が足し合わされ、厳密な優先順位はありません。[code.claude.com](https://code.claude.com/docs/ja/agent-sdk/claude-code-features)

### settings.json の合成

[Settings files and precedence - Claude Code Docs](https://code.claude.com/docs/en/settings)

1. 単一の値は、上位の階層が勝ちます
2. リストは上書きではなく結合されます
3. 権限ルール同士の衝突は、階層より種類が優先されます
4. **例外がいっぱいあります** (fallbackModel など)

### 注意点

- **`setting_sources=[]`でも完全には遮断されません。** Managed 設定、`~/.claude.json`、自動メモリ(`~/.claude/projects/<project>/memory/`)などは読まれます。自動メモリは環境変数`CLAUDE_CODE_DISABLE_AUTO_MEMORY=1`で止められます。claude.ai ログインで認証している場合は、MCP コネクタも読まれます。 [code.claude.com](https://code.claude.com/docs/ja/agent-sdk/claude-code-features)
- **古い SDK に注意してください。** Python SDK 0.1.59 以前では、空リストが省略と同じ扱いでした。 [claude-code.mintlify.app](https://claude-code.mintlify.app/en/agent-sdk/python)
- **古いドキュメントも残っています。** platform.claude.com 側のリファレンスには、省略時は何も読み込まないという逆の説明があります。code.claude.com 側を参照してください。 [platform.claude.com](https://platform.claude.com/docs/en/agent-sdk/python)
- **Bedrock を使う場合**、`[]`にすると`~/.claude/settings.json`の`env`に書いた設定も効かなくなるはずです(上の仕様からの推測です)。必要な値はシェルの環境変数か、オプションの`env`で渡してください。

---

ルールややこしすぎる...

「カレントディレクトリで Claude Code を実行したとき、settings.json にかかれた設定が最終的にどう評価されるかを出力させる方法はある?」

と聞いたら

「TypeScript SDK の resolveSettings() でほぼ実現できる」そうです。ただしアルファ版。[resolveSettings\(\)](https://code.claude.com/docs/en/agent-sdk/typescript#resolvesettings)

## その他メモ

### claude-agent-sdk が巨大で更新が頻繁

100MB 以上あるのが頻繁に更新される...

# bedrock-claude-agent-ex1

Claude Agent SDK を使ってみる練習。

参考:
[クイックスタート - Claude Code Docs](https://code.claude.com/docs/ja/agent-sdk/quickstart#python%EF%BC%88uv%EF%BC%89)

デプロイメントプラットフォームは Amazon Bedrock で
おそらく
[Amazon Bedrock の Claude (bedrock-mantle)](https://platform.claude.com/docs/ja/build-with-claude/claude-in-amazon-bedrock)
の方。

## 実行

```sh
uv sync
uv run poe ex1  # もしくは `poe ex1`
```

[オリジナル](https://code.claude.com/docs/ja/agent-sdk/quickstart#create-a-buggy-file)
からプロンプトを日本語に書き換えて、
`example/utils.py` をレビューして `dist/utils.py` へ修正版を出すようにしています。

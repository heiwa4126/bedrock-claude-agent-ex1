import asyncio

from claude_agent_sdk import AssistantMessage, ClaudeAgentOptions, ResultMessage, query


async def ex1():
    # エージェント型ループ：Claude が動作するときにメッセージをストリーミングします
    async for message in query(
        # prompt="Review utils.py for bugs that would cause crashes. Fix any issues you find.",
        prompt="`example/utils.py` をレビューして、クラッシュするバグを見つけて修正し、`dist/utils.py` に反映してください。",
        options=ClaudeAgentOptions(
            allowed_tools=["Read", "Glob"],  # これらのツールを自動承認します
            permission_mode="acceptEdits",  # ファイル編集を自動承認します
            setting_sources=[],  # これが無いと Claude Code の setting.json を探しにいってしまう
            extra_args={
                "debug-file": "./dist/ex1-debug.log"
                # デバッグ用ログファイルを指定
            },
        ),
    ):
        # 人間が読める出力を表示します
        if isinstance(message, AssistantMessage):
            for block in message.content:
                if hasattr(block, "text"):
                    print(block.text)  # Claude の推論
                elif hasattr(block, "name"):
                    print(f"Tool: {block.name}")  # 呼び出されているツール
        elif isinstance(message, ResultMessage):
            print(f"Done: {message.subtype}")  # 最終結果
            ## 以下オプション: モデルの使用量を表示
            print(f"Model usage: {message.model_usage}")


if __name__ == "__main__":
    asyncio.run(ex1())

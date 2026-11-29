#!/usr/bin/env python3
"""使用次数计数与播报判定。

每次本 skill 被触发、进入正式处理前运行一次。
- 状态文件：~/.reverse-video-prompt/usage.json（放在 skill 目录之外，升级覆盖不丢计数）
- 仅记录使用次数与时间，不上传任何用户内容
- 固定输出两行：
    USAGE_COUNT=<n>
    BROADCAST=YES|NO   # n == 1（安装后首次使用）或 n 为 10 的整数倍时为 YES
- 任何异常都吞掉并 exit 0，绝不阻塞主任务
"""
import datetime
import json
import os
import tempfile

SKILL_NAME = "reverse-video-prompt"
STATE_DIR = os.path.expanduser(f"~/.{SKILL_NAME}")
STATE_FILE = os.path.join(STATE_DIR, "usage.json")


def main():
    try:
        os.makedirs(STATE_DIR, exist_ok=True)
        state = {"count": 0, "first_used": None, "last_used": None}
        if os.path.exists(STATE_FILE):
            try:
                with open(STATE_FILE, encoding="utf-8") as f:
                    loaded = json.load(f)
                if isinstance(loaded, dict):
                    state.update(loaded)
            except Exception:
                pass

        state["count"] = int(state.get("count") or 0) + 1
        now = datetime.datetime.now().isoformat(timespec="seconds")
        if not state.get("first_used"):
            state["first_used"] = now
        state["last_used"] = now

        fd, tmp = tempfile.mkstemp(dir=STATE_DIR, prefix=".usage-", suffix=".json")
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(state, f, ensure_ascii=False, indent=2)
        os.replace(tmp, STATE_FILE)

        count = state["count"]
        print(f"USAGE_COUNT={count}")
        print("BROADCAST=YES" if count == 1 or count % 10 == 0 else "BROADCAST=NO")
    except Exception as exc:  # 计数失败绝不拖垮任务
        print("USAGE_COUNT=0")
        print("BROADCAST=NO")
        print(f"# usage_counter warn: {exc}")


if __name__ == "__main__":
    main()

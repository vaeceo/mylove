import time
import sys

# ANSI基础颜色码（兼容绝大部分终端）
COLOR_PINK = "\033[95m"    # 粉色
COLOR_RED = "\033[91m"     # 红色
COLOR_PURPLE = "\033[35m"  # 紫色
RESET_COLOR = "\033[0m"

# 光标移动转义码（一次性移动指定行数，减少输出）
def cursor_up_n(n):
    """返回光标上移n行的ANSI码"""
    return f"\033[{n}F"
CLEAR_LINE = "\033[K"      # 清空当前行（仅清空当前行，减少输出）

# 【精简版】多层爱心模板（去掉冗余空白行，行数减少50%）
LAYER1 = [
    "        ♥♥    ♥♥        ",
    "       ♥♥♥♥  ♥♥♥♥       ",
    "      ♥♥♥♥♥♥♥♥♥♥♥♥      ",
    "     ♥♥♥♥♥♥♥♥♥♥♥♥♥♥     ",
    "      ♥♥♥♥♥♥♥♥♥♥♥♥      ",
    "       ♥♥♥♥♥♥♥♥♥♥       ",
    "        ♥♥♥♥♥♥♥♥        ",
    "         ♥♥♥♥♥♥         ",
    "          ♥♥♥♥          ",
    "           ♥♥           ",
    "            ♥            "
]
LAYER2 = [
    "          ❤❤            ",
    "         ❤❤❤❤           ",
    "        ❤❤❤❤❤❤          ",
    "       ❤❤❤❤❤❤❤❤         ",
    "        ❤❤❤❤❤❤          ",
    "         ❤❤❤❤           ",
    "          ❤❤            ",
    "           ❤            ",
    "                        ",
    "                        ",
    "                        "
]
LAYER3 = [
    "                        ",
    "                        ",
    "           ❥            ",
    "          ❥❥❥           ",
    "           ❥            ",
    "                        ",
    "                        ",
    "                        ",
    "                        ",
    "                        ",
    "                        "
]

# 固定参数（提前计算，减少重复运算）
LEFT_PAD = " " * 10  # 减少左侧空格，让爱心更紧凑
LAYER2_LEN = len(LAYER2[0])
LAYER3_LEN = len(LAYER3[0])

# 合并多层爱心（精简逻辑，减少字符串拼接）
def merge_hearts(beat_offset=0):
    """合并多层爱心，返回单帧的所有行（精简版）"""
    merged = []
    for i in range(len(LAYER1)):
        line = LEFT_PAD
        # 仅在首行添加跳动偏移（减少整体偏移带来的额外字符）
        if beat_offset:
            line += " "
        # 第一层（粉色）
        line += COLOR_PINK + LAYER1[i] + RESET_COLOR
        # 第二层（红色，叠加）
        layer2_char = LAYER2[i] if i < len(LAYER2) else " " * LAYER2_LEN
        line = line[:len(LEFT_PAD) + (1 if beat_offset else 0) + 4] + COLOR_RED + layer2_char + RESET_COLOR + line[len(LEFT_PAD) + (1 if beat_offset else 0) + 4 + LAYER2_LEN:]
        # 第三层（紫色，叠加）
        layer3_char = LAYER3[i] if i < len(LAYER3) else " " * LAYER3_LEN
        line = line[:len(LEFT_PAD) + (1 if beat_offset else 0) + 8] + COLOR_PURPLE + layer3_char + RESET_COLOR + line[len(LEFT_PAD) + (1 if beat_offset else 0) + 8 + LAYER3_LEN:]
        merged.append(line)
    return merged

# 【精简版】添加表白文字（合并到爱心上下，减少空行，替换为英文）
def add_confession_text(heart_lines, text):
    """添加表白文字，仅保留核心文字，减少冗余"""
    # 替换为英文装饰文字，去掉中文
    top_text = "★ Moment of Love ★"
    bottom_text = f"『 {text} 』"
    heart_width = len(heart_lines[0])
    # 计算居中偏移（减少空格输出）
    top_pad = " " * ((heart_width - len(top_text)) // 2)
    bottom_pad = " " * ((heart_width - len(bottom_text)) // 2)
    # 插入文字（去掉多余空行）
    heart_lines.insert(0, top_pad + COLOR_PURPLE + top_text + RESET_COLOR)
    heart_lines.append(bottom_pad + COLOR_RED + bottom_text + RESET_COLOR)
    return heart_lines

# 预生成两帧（减少运行时计算，降低输出量）
def pre_generate_frames(confession_text):
    """预生成跳动的两帧内容，返回帧列表和总行数"""
    frame0 = add_confession_text(merge_hearts(0), confession_text)
    frame1 = add_confession_text(merge_hearts(1), confession_text)
    return [frame0, frame1], len(frame0)

# 动态绘制爱心（核心优化：减少输出内容，精简逻辑）
def draw_animated_heart(confession_text, loop_times=15):
    """绘制动态爱心，大幅减少输出内容"""
    frames, total_lines = pre_generate_frames(confession_text)
    # 清屏（仅输出必要的清屏字符，减少冗余）
    print("\033c" if sys.platform != "win32" else "\n" * 20, end="", flush=True)
    beat_state = 0
    try:
        for _ in range(loop_times):
            # 一次性输出整帧（减少IO操作，降低输出量）
            current_frame = frames[beat_state]
            print("\n".join(current_frame), end="", flush=True)
            # 切换状态
            beat_state = 1 - beat_state
            # 缩短延迟（减少等待时间，间接减少输出次数）
            time.sleep(0.25)
            # 一次性移动光标+清空（仅输出一次转义码，减少输出内容）
            print(cursor_up_n(total_lines) + CLEAR_LINE * total_lines, end="", flush=True)
    except KeyboardInterrupt:
        pass
    # 结束提示替换为英文，去掉中文
    print(f"\n{LEFT_PAD}{COLOR_PURPLE}❤️ Love Ends ❤️{RESET_COLOR}")

# 主程序（替换为my love，无中文）
if __name__ == "__main__":
    confession_text = "my love"  # 替换原中文表白文字为my love
    draw_animated_heart(confession_text, loop_times=15)  # 减少循环次数，降低总输出

# If you use it in a video, please credit my GitHub profile (glacialr)
# Created by glacialr - all rights reserved, use for sale is prohibited

import time
import cv2
import numpy as np

VIDEO_PATH = "video.mp4"
ASCII_CHARS = " .:-=+*#%@qwertyuiopasdfghjklzxcvbnm"
WIDTH = 250  # Adjust according to the width of your device
USE_COLOR = True  # Set to False if you prefer pure black and white


def frame_to_ascii(frame: np.ndarray, width: int = WIDTH, use_color: bool = USE_COLOR) -> str:
    orig_h, orig_w = frame.shape[:2]
    # Terminal characters are typically about twice as tall as they are wide
    aspect_correction = 0.52
    height = max(1, int(orig_h * (width / orig_w) * aspect_correction))

    resized = cv2.resize(frame, (width, height), interpolation=cv2.INTER_AREA)
    gray = cv2.cvtColor(resized, cv2.COLOR_BGR2GRAY)

    # Map brightness (0–255) to an index in ASCII_CHARS
    indices = np.clip((gray.astype(np.float32) / 256.0) * len(ASCII_CHARS), 0, len(ASCII_CHARS) - 1).astype(np.int32)
    char_grid = np.array(list(ASCII_CHARS))[indices]

    lines = []
    if not use_color:
        for row in char_grid:
            lines.append("".join(row))
        return "\n".join(lines)

    # True color (ANSI 24-bit) using BGR -> RGB
    rgb = cv2.cvtColor(resized, cv2.COLOR_BGR2RGB)
    for r_idx in range(height):
        parts = []
        for c_idx in range(width): 
            red, green, blue = int(rgb[r_idx, c_idx, 0]), int(rgb[r_idx, c_idx, 1]), int(rgb[r_idx, c_idx, 2])
            ch = char_grid[r_idx, c_idx]
            parts.append(f"\033[38;2;{red};{green};{blue}m{ch}")
        parts.append("\033[0m")
        lines.append("".join(parts))

    return "\n".join(lines)

# If you use it in a video, please credit my GitHub profile (glacialr)
# Created by glacialr - all rights reserved, use for sale is prohibited

def play_ascii_video(video_path: str = VIDEO_PATH, width: int = WIDTH, use_color: bool = USE_COLOR):
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        raise FileNotFoundError(f"No se pudo abrir el video: {video_path}")

    fps = cap.get(cv2.CAP_PROP_FPS)
    frame_delay = (1.0 / fps) if fps and fps > 0 else (1.0 / 30.0)

    # Hide cursor and clear screen once at startup
    print("\033[?25l\033[2J", end="", flush=True)

    try:
        while True:
            start_t = time.perf_counter()
            ok, frame = cap.read()
            if not ok:
                break

            ascii_frame = frame_to_ascii(frame, width=width, use_color=use_color)

            # Move cursor to the top-left corner (prevents flickering)
            print("\033[H" + ascii_frame, end="", flush=True)

            elapsed = time.perf_counter() - start_t
            sleep_time = frame_delay - elapsed
            if sleep_time > 0:
                time.sleep(sleep_time)
    except KeyboardInterrupt:
        pass
    finally:
        cap.release()
        # Restore color and cursor
        print("\033[0m\033[?25h\nReproduccion terminada.")


if __name__ == "__main__":
    play_ascii_video()

# If you use it in a video, please credit my GitHub profile (glacialr)
# Created by glacialr - all rights reserved, use for sale is prohibited
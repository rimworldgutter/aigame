import sys
import os
from PIL import Image, ImageSequence

def gif_to_spritesheet(gif_path):
    if not os.path.exists(gif_path):
        print(f"Error: Could not find {gif_path}")
        return

    try:
        # 1. GIF 파일 열기
        gif = Image.open(gif_path)
    except Exception as e:
        print(f"Error opening image: {e}")
        return

    # 2. 모든 프레임 추출
    frames = [frame.copy() for frame in ImageSequence.Iterator(gif)]
    
    if not frames:
        print("No frames found in GIF.")
        return

    # 3. 크기 계산
    num_frames = len(frames)
    frame_width = frames[0].width
    frame_height = frames[0].height
    
    # 4. 가로로 긴 새 투명 캔버스 만들기
    sheet_width = frame_width * num_frames
    sheet_height = frame_height
    spritesheet = Image.new('RGBA', (sheet_width, sheet_height), (0, 0, 0, 0))

    # 5. 프레임을 순서대로 캔버스에 붙여넣기
    for i, frame in enumerate(frames):
        # 투명도 보존을 위해 RGBA로 변환
        frame = frame.convert("RGBA")
        x_offset = i * frame_width
        spritesheet.paste(frame, (x_offset, 0), frame)

    # 6. 새 PNG 파일로 저장 (예: origin_sheet.png)
    base_name = os.path.splitext(os.path.basename(gif_path))[0]
    out_path = os.path.join(os.path.dirname(gif_path), f"{base_name}_sheet.png")
    
    spritesheet.save(out_path, format="PNG")
    print(f"✅ 완료! 총 {num_frames} 프레임의 스프라이트 시트가 생성되었습니다.")
    print(f"📁 저장된 경로: {out_path}")
    print(f"📏 시트 크기: 가로 {sheet_width}px, 세로 {sheet_height}px (1프레임당 {frame_width}x{frame_height})")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("사용법: python gif_to_sprite.py [변환할 GIF 파일 경로]")
    else:
        gif_to_spritesheet(sys.argv[1])

import os
import cv2


def detect_color_regions(image_path: str, target_color: str = "red") -> list[dict]:
    """
    指定した画像ファイルから対象色の領域を検出し、
    [{"x": int, "y": int, "width": int, "height": int}, ...] の形式で返す。
    """
    # ファイルが存在しない場合は空リストを返す
    if not os.path.exists(image_path):
        print(f"[エラー] ファイルが見つかりません: {image_path}")
        return []

    # など非対応フォーマットのチェック
    ext = os.path.splitext(image_path)[1].lower()
    if ext == ".pdf":
        print(f"[メモ] PDFは現在cv2.imread非対応: {image_path}")
        return []

    # 画像を読み込む（失敗すると None が返る）
    image = cv2.imread(image_path)
    if image is None:
        print(f"[エラー] 画像を読み込めませんでした: {image_path}")
        return []

    # 読み込んだ画像のサイズを表示
    height, width = image.shape[:2]
    print(f"[OK] 画像を読み込みました: {image_path} (width={width}, height={height})")

    # 色検出はまだ
    return []


if __name__ == "__main__":
    # 単体テスト
    detect_color_regions("samples/sample_note.png")  # PNGのテスト
    detect_color_regions("samples/sample_note.jpg")  # JPGのテスト
    detect_color_regions("samples/sample_note.pdf")  # PDFのテスト
    detect_color_regions("samples/not_found.png")    # 存在しないパスのテスト
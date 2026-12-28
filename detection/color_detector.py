import os
import cv2
import numpy as np


def extract_red_mask(image: np.ndarray) -> np.ndarray:
    """
    BGR画像をHSV色空間に変換し、赤色領域を白(255)・それ以外を黒(0)にした
    二値マスク画像を返す。
    """
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    # HSVの赤色は色相(H)が 0付近 と 180付近 の2か所に分かれているため両方取得する
    # 薄い赤マーカーも拾えるよう、彩度(S)と明度(V)の下限は少し広めに設定
    lower_red_1 = np.array([0, 40, 100])
    upper_red_1 = np.array([15, 255, 255])

    lower_red_2 = np.array([160, 40, 100])
    upper_red_2 = np.array([180, 255, 255])

    mask1 = cv2.inRange(hsv, lower_red_1, upper_red_1)
    mask2 = cv2.inRange(hsv, lower_red_2, upper_red_2)

    return cv2.bitwise_or(mask1, mask2)


def detect_color_regions(
    image_path: str,
    target_color: str = "red",
    debug_mask_path: str | None = None,
) -> list[dict]:
    """
    指定した画像ファイルから対象色の領域を検出し、
    [{"x": int, "y": int, "width": int, "height": int}, ...] の形式で返す。
    """
    # ファイルが存在しない場合は空リストを返す
    if not os.path.exists(image_path):
        print(f"[エラー] ファイルが見つかりません: {image_path}")
        return []

    # 非対応フォーマットのチェック
    ext = os.path.splitext(image_path)[1].lower()
    if ext == ".pdf":
        print(f"[メモ] PDFは現在cv2.imread非対応: {image_path}")
        return []

    # 画像を読み込む（失敗すると None が返る）
    image = cv2.imread(image_path)
    if image is None:
        print(f"[エラー] 画像を読み込めませんでした: {image_path}")
        return []

    height, width = image.shape[:2]
    print(f"[OK] 画像を読み込みました: {image_path} (width={width}, height={height})")

    # HSV変換して赤色領域を抽出
    mask = extract_red_mask(image)
    white_pixels = int(cv2.countNonZero(mask))
    print(f"[OK] 赤色抽出完了: 検出ピクセル数 = {white_pixels}")

    # 確認用のマスク画像を保存（結果確認用）
    if debug_mask_path:
        os.makedirs(os.path.dirname(debug_mask_path) or ".", exist_ok=True)
        cv2.imwrite(debug_mask_path, mask)
        print(f"[OK] 確認用マスク画像を保存しました: {debug_mask_path}")

    return []


if __name__ == "__main__":
    # 単体テスト
    detect_color_regions(
        "samples/sample_note.png",
        debug_mask_path="samples/mask_check.png",
    )
    print("---")
    detect_color_regions("samples/sample_note.jpg")
    print("---")
    detect_color_regions("samples/sample_note.pdf")
    print("---")
    detect_color_regions("samples/not_found.png")
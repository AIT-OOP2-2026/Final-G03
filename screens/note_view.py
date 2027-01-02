import sys
from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtGui import QColor, QPainter, QPixmap
from PySide6.QtWidgets import (
    QApplication,
    QButtonGroup,
    QCheckBox,
    QComboBox,
    QFrame,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMainWindow,
    QPushButton,
    QSizePolicy,
    QSlider,
    QVBoxLayout,
    QWidget,
)


class AspectRatioImageLabel(QLabel):
    """縦横比（アスペクト比）を保ったまま画像を表示する専用ラベル"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self._pixmap: QPixmap | None = None
        # 画像を中央揃えにする
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)
        # 親レイアウトが伸縮したときにラベル領域が広がるように設定
        self.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Expanding,
        )
        # ウィンドウを極端に小さくしても破綻しにくい最小サイズ
        self.setMinimumSize(200, 200)

    def set_source_pixmap(self, pixmap: QPixmap) -> None:
        """表示したい元の画像を保持し、現在の枠サイズに合わせて描画する"""
        self._pixmap = pixmap
        self._update_scaled_pixmap()

    def resizeEvent(self, event) -> None:
        """ウィンドウや中央領域のサイズが変わるたびに画像を再スケーリングする"""
        super().resizeEvent(event)
        self._update_scaled_pixmap()

    def _update_scaled_pixmap(self) -> None:
        """元画像の縦横比を維持して現在のサイズ内に収める"""
        if self._pixmap is None or self._pixmap.isNull():
            return

        # KeepAspectRatio により、縦長・横長どちらの資料でも歪まずに収まる
        scaled = self._pixmap.scaled(
            self.size(),
            Qt.AspectRatioMode.KeepAspectRatio,
            Qt.TransformationMode.SmoothTransformation,
        )
        super().setPixmap(scaled)


class NoteView(QWidget):
    """ノート編集・暗記画面のベースWidget"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("NoteView")

        # 画面全体の縦レイアウト（上：ツールバー / 中：3列本体 / 下：操作バー）
        root_layout = QVBoxLayout(self)
        root_layout.setContentsMargins(0, 0, 0, 0)
        root_layout.setSpacing(0)

        # 1. 上部バーを追加
        root_layout.addWidget(self._create_top_bar())

        # 2. 中央の3列エリア（左：検出設定 / 中：画像 / 右：レイヤー管理）
        body_layout = QHBoxLayout()
        body_layout.setContentsMargins(12, 12, 12, 12)
        body_layout.setSpacing(12)

        left_panel = self._create_left_panel()
        center_area = self._create_center_area()
        right_panel = self._create_right_panel()

        # stretch=0 の左右パネルは幅固定、stretch=1 の中央エリアだけが伸縮する
        body_layout.addWidget(left_panel, stretch=0)
        body_layout.addWidget(center_area, stretch=1)
        body_layout.addWidget(right_panel, stretch=0)

        # 本体エリアに stretch=1 を渡し、ウィンドウ高さの変更をここが吸収する
        root_layout.addLayout(body_layout, stretch=1)

        # 3. 下部バー（追加・削除のみ。保存・書き出し・ズームは置かない）
        root_layout.addWidget(self._create_bottom_bar())

        # QSSファイルを読み込んで見た目を整える
        self._load_stylesheet()

        # 単体確認用の縦長ダミー資料画像をセット
        self.image_label.set_source_pixmap(self._create_sample_vertical_pixmap())

    def _create_top_bar(self) -> QFrame:
        """上部バー：一覧へ・名前・左右矢印・ページ管理・学習状況・複製・暗記設定"""
        bar = QFrame(self)
        bar.setObjectName("TopBar")
        layout = QHBoxLayout(bar)
        layout.setContentsMargins(12, 8, 12, 8)
        layout.setSpacing(8)

        # 一覧へ戻るボタン（C-2以降で遷移を接続）
        self.back_button = QPushButton("＜ 一覧へ")
        self.back_button.setEnabled(False)

        # ノート名の表示欄（macOSのテーマ差で白飛びしないよう文字色を明示）
        self.note_name_edit = QLineEdit("物理 第3回ノート")
        self.note_name_edit.setObjectName("NoteNameEdit")
        self.note_name_edit.setMinimumWidth(180)
        self.note_name_edit.setReadOnly(True)
        self.note_name_edit.setStyleSheet(
            "background-color: #f8fafc; color: #1e293b; "
            "border: 1px solid #cbd5e1; border-radius: 6px; padding: 4px 8px;"
        )

        # ページ移動用の左右矢印と現在位置ラベル（C-2で実装）
        self.prev_page_button = QPushButton("←")
        self.prev_page_button.setFixedWidth(34)
        self.prev_page_button.setEnabled(False)

        self.page_indicator_label = QLabel("1 / 1")
        self.page_indicator_label.setObjectName("PageIndicator")

        self.next_page_button = QPushButton("→")
        self.next_page_button.setFixedWidth(34)
        self.next_page_button.setEnabled(False)

        # ページ管理ボタン（C-2以降で接続）
        self.page_manage_button = QPushButton("ページ管理")
        self.page_manage_button.setEnabled(False)

        # 右寄せの補助ボタン群
        self.status_button = QPushButton("学習状況")
        self.status_button.setCheckable(True)
        self.status_button.setEnabled(False)

        self.duplicate_button = QPushButton("複製")
        self.duplicate_button.setEnabled(False)

        self.study_settings_button = QPushButton("暗記設定")
        self.study_settings_button.setObjectName("PrimaryButton")
        self.study_settings_button.setEnabled(False)

        layout.addWidget(self.back_button)
        layout.addWidget(self.note_name_edit)
        layout.addSpacing(8)
        layout.addWidget(self.prev_page_button)
        layout.addWidget(self.page_indicator_label)
        layout.addWidget(self.next_page_button)
        layout.addWidget(self.page_manage_button)
        # ここから先を右側に寄せるための余白
        layout.addStretch(1)
        layout.addWidget(self.status_button)
        layout.addWidget(self.duplicate_button)
        layout.addWidget(self.study_settings_button)

        return bar

    def _create_left_panel(self) -> QFrame:
        """左パネル：隠す設定（検出対象色・感度・チェック項目・プリセット・自動マスク実行）"""
        panel = QFrame(self)
        panel.setObjectName("SidePanel")
        panel.setFixedWidth(240)

        layout = QVBoxLayout(panel)
        layout.setContentsMargins(14, 14, 14, 14)
        layout.setSpacing(10)

        title = QLabel("隠す設定")
        title.setObjectName("PanelTitle")
        layout.addWidget(title)

        # モード切替風のボタン（手書きノート / 授業資料）
        mode_layout = QHBoxLayout()
        mode_group = QButtonGroup(self)
        self.handwriting_mode_btn = QPushButton("手書きノート")
        self.handwriting_mode_btn.setCheckable(True)
        self.handwriting_mode_btn.setChecked(True)
        self.handwriting_mode_btn.setEnabled(False)

        self.material_mode_btn = QPushButton("授業資料")
        self.material_mode_btn.setCheckable(True)
        self.material_mode_btn.setEnabled(False)

        mode_group.addButton(self.handwriting_mode_btn)
        mode_group.addButton(self.material_mode_btn)
        mode_layout.addWidget(self.handwriting_mode_btn)
        mode_layout.addWidget(self.material_mode_btn)
        layout.addLayout(mode_layout)

        # 検出対象色の選択エリア
        color_title = QLabel("検出対象色")
        color_title.setStyleSheet("color: #1e293b;")
        layout.addWidget(color_title)

        color_row = QHBoxLayout()
        for color_name, hex_code in [
            ("赤", "#e53935"),
            ("青", "#1e88e5"),
            ("緑", "#43a047"),
        ]:
            btn = QPushButton(color_name)
            btn.setFixedHeight(30)
            btn.setStyleSheet(
                f"background-color: {hex_code}; color: #ffffff; border-radius: 6px;"
            )
            btn.setEnabled(False)
            color_row.addWidget(btn)
        layout.addLayout(color_row)

        # 感度調整スライダー
        slider_title = QLabel("感度調整（閾値）")
        slider_title.setStyleSheet("color: #1e293b;")
        layout.addWidget(slider_title)

        self.sensitivity_slider = QSlider(Qt.Orientation.Horizontal)
        self.sensitivity_slider.setRange(0, 100)
        self.sensitivity_slider.setValue(65)
        self.sensitivity_slider.setEnabled(False)
        layout.addWidget(self.sensitivity_slider)

        # 検出オプションのチェックボックス（macOSで無効化時に文字が消えないよう色を明示）
        self.bold_check = QCheckBox("太文字を自動認識して隠す")
        self.red_text_check = QCheckBox("赤色文字を隠す")
        self.blue_text_check = QCheckBox("青色文字を隠す")
        for cb in (self.bold_check, self.red_text_check, self.blue_text_check):
            cb.setStyleSheet("color: #334155;")
            cb.setEnabled(False)
            layout.addWidget(cb)

        # 先生別プリセット選択
        preset_title = QLabel("プリセット:")
        preset_title.setStyleSheet("color: #1e293b;")
        layout.addWidget(preset_title)

        self.preset_combo = QComboBox()
        self.preset_combo.addItems(["佐藤先生（板書）", "デフォルト設定"])
        self.preset_combo.setStyleSheet(
            "background-color: #ffffff; color: #334155; "
            "border: 1px solid #cbd5e1; border-radius: 6px; padding: 4px 8px;"
        )
        self.preset_combo.setEnabled(False)
        layout.addWidget(self.preset_combo)

        # 自動マスク実行ボタン
        self.auto_mask_button = QPushButton("★ 自動マスク実行")
        self.auto_mask_button.setObjectName("PrimaryButton")
        self.auto_mask_button.setEnabled(False)
        layout.addWidget(self.auto_mask_button)

        # 残りの縦スペースを下に詰める
        layout.addStretch(1)
        return panel

    def _create_center_area(self) -> QFrame:
        """中央エリア：縦横比を保って伸縮する画像表示枠"""
        area = QFrame(self)
        area.setObjectName("CanvasArea")

        layout = QVBoxLayout(area)
        layout.setContentsMargins(12, 12, 12, 12)
        layout.setSpacing(0)

        self.image_label = AspectRatioImageLabel(area)
        layout.addWidget(self.image_label, stretch=1)

        return area

    def _create_right_panel(self) -> QFrame:
        """右パネル：マスクレイヤー管理"""
        panel = QFrame(self)
        panel.setObjectName("SidePanel")
        panel.setFixedWidth(240)

        layout = QVBoxLayout(panel)
        layout.setContentsMargins(14, 14, 14, 14)
        layout.setSpacing(10)

        title = QLabel("レイヤー管理")
        title.setObjectName("PanelTitle")
        layout.addWidget(title)

        # C-5で本実装するまでの仮レイヤー表示
        # macOSでQListWidget:disabledが白飛びする問題を避けるためQFrame+QLabelで構成する
        list_box = QFrame(panel)
        list_box.setObjectName("LayerListBox")
        list_box.setStyleSheet(
            "background-color: #f8fafc; border: 1px solid #e2e8f0; border-radius: 6px;"
        )
        list_layout = QVBoxLayout(list_box)
        list_layout.setContentsMargins(10, 10, 10, 10)
        list_layout.setSpacing(8)

        self.layer_labels: list[QLabel] = []
        for text in (
            "手動マスク (3個)",
            "自動マスク (5個)",
            "背景資料 (sample.png)",
        ):
            lbl = QLabel(text, list_box)
            lbl.setStyleSheet(
                "color: #1e293b; background: transparent; border: none; font-size: 13px;"
            )
            list_layout.addWidget(lbl)
            self.layer_labels.append(lbl)

        list_layout.addStretch(1)
        layout.addWidget(list_box, stretch=1)

        # レイヤー情報の補足テキスト
        self.layer_info_label = QLabel("マスク総数: 8個（仮表示）")
        self.layer_info_label.setObjectName("SubText")
        layout.addWidget(self.layer_info_label)

        return panel

    def _create_bottom_bar(self) -> QFrame:
        """下部バー：追加・削除のみ（保存・書き出し・ズームは置かない）"""
        bar = QFrame(self)
        bar.setObjectName("BottomBar")

        layout = QHBoxLayout(bar)
        layout.setContentsMargins(12, 8, 12, 8)
        layout.setSpacing(10)

        # 左右に stretch を置いてボタンを中央揃えにする
        layout.addStretch(1)

        self.add_button = QPushButton("＋ 追加")
        self.add_button.setEnabled(False)

        self.delete_button = QPushButton("削除")
        self.delete_button.setEnabled(False)

        layout.addWidget(self.add_button)
        layout.addWidget(self.delete_button)

        layout.addStretch(1)
        return bar

    def _load_stylesheet(self) -> None:
        """styles/note_view.qss が存在する場合のみ読み込む"""
        # screens/note_view.py から1つ上がって styles/note_view.qss を参照する
        qss_path = Path(__file__).resolve().parent.parent / "styles" / "note_view.qss"
        if qss_path.exists():
            self.setStyleSheet(qss_path.read_text(encoding="utf-8"))

    def _create_sample_vertical_pixmap(self) -> QPixmap:
        """単体起動テスト用の縦長資料イメージ（600 x 900）をメモリ上に生成する"""
        pixmap = QPixmap(600, 900)
        pixmap.fill(QColor("#ffffff"))

        painter = QPainter(pixmap)
        # 外枠の薄いグレー線
        painter.setPen(QColor("#cbd5e1"))
        painter.drawRect(1, 1, 597, 897)

        # ノートの罫線イメージ
        painter.setPen(QColor("#e2e8f0"))
        for y in range(90, 860, 40):
            painter.drawLine(40, y, 560, y)

        # 見出しと仮の赤いマスク表現
        painter.setPen(QColor("#1e293b"))
        painter.drawText(50, 60, "物理 第3回：縦長資料サンプル (600 x 900)")

        painter.fillRect(60, 110, 220, 32, QColor(229, 57, 53, 140))
        painter.fillRect(60, 190, 310, 32, QColor(229, 57, 53, 140))
        painter.fillRect(60, 350, 260, 32, QColor(229, 57, 53, 140))
        painter.fillRect(60, 590, 180, 32, QColor(100, 116, 139, 160))

        # 縦横比が崩れていないか目で確認しやすい円形（真円のままなら歪みなし）
        painter.setPen(QColor("#475569"))
        painter.drawEllipse(380, 260, 140, 140)
        painter.end()

        return pixmap


def main() -> int:
    app = QApplication(sys.argv)
    window = QMainWindow()
    window.setWindowTitle("かくすとテスト - ノート画面")
    window.resize(1100, 720)

    note_view = NoteView(window)
    window.setCentralWidget(note_view)

    window.show()
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
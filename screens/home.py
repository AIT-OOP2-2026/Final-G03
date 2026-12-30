from pathlib import Path
from PySide6.QtWidgets import (
    QWidget, QLabel, QPushButton,
    QVBoxLayout, QHBoxLayout, QGridLayout,
    QLineEdit, QComboBox, QFrame, QScrollArea
)
from PySide6.QtCore import Qt


class HomeScreen(QWidget):
    """ノートの一覧表示や新規作成を行うトップ画面"""

    def __init__(self):
        # QWidgetの初期化
        super().__init__()

        # 画面全体のレイアウトを縦方向に設定する
        main_layout = QVBoxLayout(self)

        # 画面の外側の余白と各レイアウト間の間隔を設定する
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(20)

        # ウィンドウを小さくしすぎて表示が崩れることを防ぐ
        self.setMinimumSize(600, 420)

        # ==============================
        # スタイルシートの読み込み
        # ==============================

        # スタイルシートからトップ画面を指定できるようにする
        self.setObjectName("home")

        # プロジェクトのルートフォルダを取得する
        base_dir = Path(__file__).resolve().parent.parent

        # トップ画面用のスタイルシートのパスを取得する
        style_path = base_dir / "styles" / "home.qss"

        # スタイルシートを読み込み、画面に適用する
        with open(style_path, encoding="utf-8") as file:
            self.setStyleSheet(file.read())

        # ==============================
        # ヘッダー部分
        # ==============================

        # ヘッダー部分の背景色を設定するための枠を作成する
        header_frame = QFrame()
        header_frame.setObjectName("header")

        # アプリ名と操作ボタンを横方向に配置する
        header = QHBoxLayout(header_frame)

        # 内側の余白を左・上・右・下の順に設定する
        header.setContentsMargins(24, 18, 24, 18)

        # アプリ名の表示
        title = QLabel("かくすとテスト")
        title.setStyleSheet("font-size: 26px; font-weight: bold;")

        # 新規ノート作成ボタン
        new_button = QPushButton("＋ 新規ノート作成")
        new_button.setObjectName("primary")

        # フォルダ作成ボタン（作成処理は今後実装する）
        folder_button = QPushButton("＋ フォルダ作成")

        # アプリ名を左側、操作ボタンを右側に配置する
        header.addWidget(title)
        header.addStretch()
        header.addWidget(new_button)
        header.addWidget(folder_button)

        # ヘッダーを画面全体のレイアウトに追加する
        main_layout.addWidget(header_frame)

        # ==============================
        # 表示確認用の仮データ
        # ==============================

        # フォルダ名と中にあるノートの件数
        folders = [{"name": "物理", "count": 3}]

        # ホーム直下のノート
        notes = ["情報科学 講義資料", "数学Ⅱ 演習まとめ"]

        # ==============================
        # 検索・並び替え部分
        # ==============================

        # 項目数、並び替え、検索欄を横方向に配置する
        toolbar = QHBoxLayout()
        toolbar.setContentsMargins(24, 0, 24, 0)

        # ホーム直下のフォルダとノートを合わせて数える
        total_count = len(folders) + len(notes)
        note_count = QLabel(f"<b>ホーム</b>（{total_count}件）")
        note_count.setStyleSheet("font-size: 20px;")

        # ノートの表示順を選択するためのプルダウン
        sort_box = QComboBox()
        sort_box.addItems(["更新日時順", "名前順"])

        # フォルダ名やノート名を入力して検索するための入力欄
        search_box = QLineEdit()
        search_box.setPlaceholderText("フォルダ・ノートを検索...")
        search_box.setFixedWidth(200)

        # 項目数を左側、並び替えと検索欄を右側に配置する
        toolbar.addWidget(note_count)
        toolbar.addStretch()
        toolbar.addWidget(sort_box)
        toolbar.addWidget(search_box)

        main_layout.addLayout(toolbar)

        # ==============================
        # スクロール領域の作成
        # ==============================

        # ノートが増えた場合に一覧部分だけをスクロールできるようにする
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.Shape.NoFrame)

        # スクロール領域の中にノートを配置するための土台を作成する
        content = QWidget()
        content.setObjectName("notes")

        scroll.setWidget(content)
        main_layout.addWidget(scroll)

        # ==============================
        # ノート一覧部分
        # ==============================

        # ノートを縦横の格子状に配置する
        self.grid = QGridLayout(content)

        # ノート一覧の外側の余白を設定する
        self.grid.setContentsMargins(24, 0, 24, 24)

        # カード同士の間隔を設定する
        self.grid.setSpacing(18)

        # カードを画面上部に寄せて配置する
        self.grid.setAlignment(Qt.AlignmentFlag.AlignTop)

        # ウィンドウサイズ変更時に再配置できるようにカードを保存する
        self.cards = []

        # 現在表示しているカードの列数
        self.columns = 0

        # フォルダを先に追加し、その後にホーム直下のノートを並べる
        for folder in folders:
            card = self.create_card(
                folder["name"], is_folder=True, note_count=folder["count"]
            )
            self.cards.append(card)

        for name in notes:
            self.cards.append(self.create_card(name))

    def create_card(self, name, is_folder=False, note_count=0):
        """フォルダとノートで共通のカードを作成する"""

        # 種類に応じてスタイルシートの背景色と枠線を切り替える
        card = QFrame()
        if is_folder:
            card.setObjectName("folderCard")
        else:
            card.setObjectName("card")

        # カード内の各項目を縦方向に配置する
        card_layout = QVBoxLayout(card)

        # カード内の余白と各項目の間隔を設定する
        card_layout.setContentsMargins(18, 18, 18, 18)
        card_layout.setSpacing(12)

        # フォルダ名またはノート名を表示する
        note_title = QLabel(name)
        note_title.setObjectName("noteTitle")

        card_layout.addWidget(note_title)

        # ------------------------------
        # サムネイル部分
        # ------------------------------

        # フォルダはアイコン、ノートは画像の代わりに仮の文字を表示する
        if is_folder:
            thumbnail = QLabel("📁")
            thumbnail.setObjectName("folderPreview")
        else:
            thumbnail = QLabel("画像プレビュー")
            thumbnail.setObjectName("preview")

        # 文字を中央に配置し、表示領域の高さを固定する
        thumbnail.setAlignment(Qt.AlignmentFlag.AlignCenter)
        thumbnail.setFixedHeight(180)

        card_layout.addWidget(thumbnail)

        # ------------------------------
        # カード情報部分
        # ------------------------------

        # 最終更新日時と学習状況を表示する
        # 現時点では表示確認用の仮データを使用する
        card_layout.addWidget(QLabel("最終更新：2026/12/24"))

        # フォルダは中のノート数、ノートは学習状況を表示する
        if is_folder:
            card_layout.addWidget(QLabel(f"ノート数：{note_count}件"))
        else:
            card_layout.addWidget(QLabel("問題数：10問　正答率：80%"))

        # ------------------------------
        # カードごとの操作ボタン
        # ------------------------------

        # 操作ボタンを横方向に配置する
        buttons = QHBoxLayout()

        # フォルダまたはノートを開くボタン
        open_button = QPushButton("開く")
        open_button.setObjectName("primary")

        # 「開く」を左側、「編集」「削除」を右側に配置する
        # 各ボタンの処理は今後実装する
        buttons.addWidget(open_button)
        buttons.addStretch()
        buttons.addWidget(QPushButton("編集"))
        buttons.addWidget(QPushButton("削除"))

        # 操作ボタンをカードの下部に追加する
        card_layout.addLayout(buttons)

        # 呼び出し元で一覧に追加できるようにカードを返す
        return card

    # ==============================
    # ウィンドウサイズ変更時の処理
    # ==============================

    def resizeEvent(self, event):
        """ウィンドウの幅に合わせてノートの配置を変更する"""

        # QWidgetが持つサイズ変更時の処理を実行する
        super().resizeEvent(event)

        # ノート一覧の左右の余白を取得する
        margins = self.grid.contentsMargins()

        # 左右の余白を除いた表示可能な幅を取得する
        width = self.width() - margins.left() - margins.right()

        # カード1枚あたりに確保したい横幅
        card_width = 320

        # カード同士の間隔
        spacing = self.grid.horizontalSpacing()

        # カード間の余白を考慮して表示可能な列数を計算する
        columns = (width + spacing) // (card_width + spacing)

        # 表示列数を1〜3列に制限する
        columns = max(1, min(3, columns))

        # 列数に変更がない場合は再配置を行わない
        if columns == self.columns:
            return

        # 現在の列数を更新する
        self.columns = columns

        # 各カードの表示位置を計算して再配置する
        for index, card in enumerate(self.cards):

            # カードの番号から行番号と列番号を求める
            row = index // columns
            column = index % columns

            # 計算した位置にカードを配置する
            self.grid.addWidget(card, row, column)


# ==============================
# トップ画面単体での動作確認
# ==============================

# home.pyを直接実行した場合のみ以下の処理を実行する
# main.pyからインポートした場合には実行されない
if __name__ == "__main__":
    import sys
    from PySide6.QtWidgets import QApplication

    # GUIアプリケーションを初期化する
    app = QApplication(sys.argv)

    # トップ画面を作成し、タイトルと初期サイズを設定する
    window = HomeScreen()
    window.setWindowTitle("かくすとテスト")
    window.resize(1200, 700)

    # トップ画面を表示する
    window.show()

    # ウィンドウを閉じるまでユーザーの操作を受け付ける
    sys.exit(app.exec())
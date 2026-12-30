from PySide6.QtWidgets import (
    QWidget, QLabel, QPushButton,
    QVBoxLayout, QHBoxLayout,
    QLineEdit, QComboBox, QFrame
)
from PySide6.QtCore import Qt


class HomeScreen(QWidget):
    """ノートの一覧表示や新規作成を行うトップ画面"""

    def __init__(self):
        # QWidgetの初期化
        super().__init__()

        # ヘッダー、検索欄、ノート一覧を縦方向に配置する
        main_layout = QVBoxLayout(self)

        # ==============================
        # ヘッダー部分
        # ==============================

        # アプリ名と操作ボタンを横方向に配置する
        header = QHBoxLayout()

        # アプリ名の表示
        title = QLabel("かくすとテスト")
        title.setStyleSheet("font-size: 26px; font-weight: bold;")

        # 新規ノート作成・ファイル読み込み用のボタン
        # ボタンを押した際の処理は今後実装する
        new_button = QPushButton("＋ 新規ノート作成")
        open_button = QPushButton("ファイルを開く")

        # アプリ名を左側、操作ボタンを右側に配置する
        header.addWidget(title)
        header.addStretch()
        header.addWidget(new_button)
        header.addWidget(open_button)

        # ヘッダーを画面全体のレイアウトに追加する
        main_layout.addLayout(header)

        # ==============================
        # 検索・並び替え部分
        # ==============================

        # ノート件数、並び替え、検索欄を横方向に配置する
        toolbar = QHBoxLayout()

        # 登録されているノートの件数を表示する
        # 現時点では表示確認用に3件で固定している
        note_count = QLabel("すべてのノート（3件）")
        note_count.setStyleSheet("font-size: 20px; font-weight: bold;")

        # ノートの表示順を選択するためのプルダウン
        sort_box = QComboBox()
        sort_box.addItems(["更新日時順", "名前順"])

        # ノート名を入力して検索するための入力欄
        search_box = QLineEdit()
        search_box.setPlaceholderText("ノートを検索...")
        search_box.setFixedWidth(200)

        # ノート件数を左側、並び替えと検索欄を右側に配置する
        toolbar.addWidget(note_count)
        toolbar.addStretch()
        toolbar.addWidget(sort_box)
        toolbar.addWidget(search_box)

        main_layout.addLayout(toolbar)

        # ==============================
        # ノート一覧部分
        # ==============================

        # 各ノートのカードを横方向に配置する
        note_layout = QHBoxLayout()

        # レイアウトの表示確認用の仮データ
        # 今後は保存済みのノートデータに置き換える
        notes = [
            "物理 第3回ノート",
            "情報科学 講義資料",
            "数学Ⅱ 演習まとめ"
        ]

        # ノートの件数分、同じ構造のカードを作成する
        for name in notes:

            # ノートごとの表示領域を枠で囲む
            card = QFrame()
            card.setFrameShape(QFrame.Shape.StyledPanel)

            # カード内の各項目を縦方向に配置する
            card_layout = QVBoxLayout(card)

            # ノートのタイトルを表示する
            card_layout.addWidget(QLabel(name))

            # ノートのサムネイルを表示する領域
            # 現時点では画像の代わりに文字を表示している
            thumbnail = QLabel("画像プレビュー")
            thumbnail.setAlignment(Qt.AlignmentFlag.AlignCenter)
            thumbnail.setFixedHeight(180)
            thumbnail.setStyleSheet("background-color: #eeeeee;")

            card_layout.addWidget(thumbnail)

            # 最終更新日時と学習状況を表示する
            # 現時点では表示確認用の仮データを使用する
            card_layout.addWidget(QLabel("最終更新：2026/12/24"))
            card_layout.addWidget(QLabel("問題数：10問　正答率：80%"))

            # ------------------------------
            # ノートごとの操作ボタン
            # ------------------------------

            buttons = QHBoxLayout()

            # 「開く」を左側、「編集」「削除」を右側に配置する
            # 各ボタンの処理は今後実装する
            buttons.addWidget(QPushButton("開く"))
            buttons.addStretch()
            buttons.addWidget(QPushButton("編集"))
            buttons.addWidget(QPushButton("削除"))

            # 操作ボタンをカードの下部に追加する
            card_layout.addLayout(buttons)

            # 作成したカードをノート一覧に追加する
            note_layout.addWidget(card)

        # ノート一覧を画面全体のレイアウトに追加する
        main_layout.addLayout(note_layout)

        # 画面下部に余白を設け、各項目を上部に寄せる
        main_layout.addStretch()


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
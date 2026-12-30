from PySide6.QtWidgets import (
    QDialog, QLabel, QPushButton,
    QVBoxLayout, QHBoxLayout,
    QLineEdit, QComboBox, QListWidget
)


class CreateNoteDialog(QDialog):
    """新しいノートを作成するためのダイアログ"""

    def __init__(self, parent=None):
        # QDialogの初期化
        super().__init__(parent)

        # ダイアログのタイトルを設定する
        self.setWindowTitle("新規ノート作成")

        # ダイアログの初期サイズと最小サイズを設定する
        self.resize(500, 550)
        self.setMinimumSize(400, 450)

        # ==============================
        # 画面全体のレイアウト
        # ==============================

        # 各項目を上から下に配置する
        main_layout = QVBoxLayout(self)

        # 画面の内側の余白を設定する
        main_layout.setContentsMargins(24, 24, 24, 24)

        # 各項目の間隔を設定する
        main_layout.setSpacing(12)

        # ==============================
        # タイトル部分
        # ==============================

        # ダイアログ内の見出しを表示する
        title = QLabel("新規ノート作成")
        title.setStyleSheet("font-size: 22px; font-weight: bold;")

        main_layout.addWidget(title)

        # ==============================
        # ノート名の入力部分
        # ==============================

        # ノート名の入力欄の見出し
        name_label = QLabel("ノート名")

        # 作成するノートの名前を入力する
        # 後から入力内容を取得するため、selfを付けて保持する
        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText(
            "ノート名を入力してください"
        )

        main_layout.addWidget(name_label)
        main_layout.addWidget(self.name_input)

        # ==============================
        # 保存先フォルダの選択部分
        # ==============================

        # 保存先フォルダの見出し
        folder_label = QLabel("保存先フォルダ")

        # ノートの保存先を選択するプルダウン
        self.folder_box = QComboBox()

        # 現時点では表示確認用の仮データを使用する
        # 今後は保存済みのフォルダ情報を取得して表示する
        self.folder_box.addItems([
            "ホーム",
            "物理",
            "数学"
        ])

        main_layout.addWidget(folder_label)
        main_layout.addWidget(self.folder_box)

        # ==============================
        # 資料追加部分
        # ==============================

        # 見出しと資料追加ボタンを横方向に配置する
        file_layout = QHBoxLayout()

        # 登録する資料の見出し
        file_label = QLabel("登録する資料")

        # 画像ファイルを選択するためのボタン
        # ファイル選択処理は今後実装する
        self.add_button = QPushButton("＋ 資料を追加")

        # 見出しを左側、追加ボタンを右側に配置する
        file_layout.addWidget(file_label)
        file_layout.addStretch()
        file_layout.addWidget(self.add_button)

        main_layout.addLayout(file_layout)

        # 対応しているファイル形式を表示する
        # PDFは画像変換処理の完成後に対応する
        file_info = QLabel("PNG・JPEG（複数選択可）")

        main_layout.addWidget(file_info)

        # ==============================
        # 選択した資料の一覧表示
        # ==============================

        # 選択したファイルを一覧表示するための領域
        # 今後は選択したファイル名を追加していく
        self.file_list = QListWidget()

        # 最低限の表示領域を確保する
        self.file_list.setMinimumHeight(120)

        # 余った縦方向のスペースを一覧表示に割り当てる
        main_layout.addWidget(self.file_list, 1)

        # ==============================
        # 資料の並び替え・削除部分
        # ==============================

        # 各操作ボタンを横方向に配置する
        edit_layout = QHBoxLayout()

        # 選択した資料を1つ上に移動するボタン
        self.up_button = QPushButton("↑ 上へ")

        # 選択した資料を1つ下に移動するボタン
        self.down_button = QPushButton("↓ 下へ")

        # 選択した資料を一覧から削除するボタン
        self.remove_button = QPushButton("削除")

        # ボタンを左側にまとめて配置する
        edit_layout.addWidget(self.up_button)
        edit_layout.addWidget(self.down_button)
        edit_layout.addWidget(self.remove_button)
        edit_layout.addStretch()

        main_layout.addLayout(edit_layout)

        # ==============================
        # 合計ページ数の表示
        # ==============================

        # 登録する資料の合計ページ数を表示する
        # 今後は資料の追加・削除に応じて更新する
        self.page_count = QLabel("合計：0ページ")

        main_layout.addWidget(self.page_count)

        # ==============================
        # 作成・キャンセルボタン
        # ==============================

        # 画面下部の操作ボタンを横方向に配置する
        button_layout = QHBoxLayout()

        # ノート作成を中止するボタン
        cancel_button = QPushButton("キャンセル")

        # 入力した内容でノートを作成するボタン
        self.create_button = QPushButton("作成")

        # キャンセルボタンが押されたらダイアログを閉じる
        cancel_button.clicked.connect(self.reject)

        # 作成処理が未実装のため、一時的に無効にする
        self.create_button.setEnabled(False)

        # 操作ボタンを右側に配置する
        button_layout.addStretch()
        button_layout.addWidget(cancel_button)
        button_layout.addWidget(self.create_button)

        main_layout.addLayout(button_layout)


# ==============================
# 新規ノート作成画面単体での動作確認
# ==============================

# create_note.pyを直接実行した場合のみ以下の処理を実行する
# 他のファイルからインポートした場合には実行されない
if __name__ == "__main__":
    import sys
    from PySide6.QtWidgets import QApplication

    # GUIアプリケーションを初期化する
    app = QApplication(sys.argv)

    # 新規ノート作成ダイアログを作成する
    dialog = CreateNoteDialog()

    # ダイアログを表示する
    dialog.show()

    # ウィンドウを閉じるまでユーザーの操作を受け付ける
    sys.exit(app.exec())
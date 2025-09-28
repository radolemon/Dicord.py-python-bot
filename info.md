# このDiscord Botについての説明（ 情報 ）

##目次
- [前提（はじめに）](#前提はじめに)
- [説明](#説明)

## 前提（はじめに）
- pythonのinstall方法
    - windowsの場合
        - [pythonのHP](https://www.python.org/downloads/windows/)にアクセスしてPC環境にあったバージョンを選んでダウンロードしてください
        - [わかりやすい動画](https://youtu.be/w5wfUhiVGYs?si=sSPwT_He0A3hviNu&t=47)

    - linuxの場合
        - コンソールで次のコマンドを入力してください
        ```bash
        sudo apt install python3
        ```

- pythonのツールのダウンロードをしてください
```bash
# windowsの場合
python get-pip.py

# linuxの場合
sudo apt install python3-pip
```

- Discord Developerでbotのアカウントの作成をしてください
    - [DiscordDeveloper](https://discord.com/developers/applications/)
    - [作り方例(youtube)](https://youtu.be/w5wfUhiVGYs?si=sMiBva5ktrenHOoO&t=402)

- コンソールでdiscord.py tomlのライブラリをインストールしてください。
```bash
# linuxの場合
pip install discord.py
pip install toml

# windowsの場合
python.exe -m pip install discord.py
python.exe -m pip install toml
```

- 生成したtokenはconfig.tomlのtokenに入れてください

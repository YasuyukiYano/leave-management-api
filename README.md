
# Leave Management API

FastAPIとSQLAlchemyを使用した、社員・休暇申請管理のバックエンドAPIです。

## 開発目的

Pythonによるバックエンド開発の学習成果として、人事労務業務を想定したREST APIを開発しています。

データベース設計、業務ロジックの分離、入力検証、自動テストを重視しています。

## 使用技術

- Python 3.14
- FastAPI
- SQLAlchemy 2.x
- Pydantic
- SQLite
- pytest

## 実装状況

### 実装済み
- 社員・休暇申請のORMモデル
- 社員と休暇申請のリレーション
- SQLiteへの接続設定
- 社員データの登録・検索（動作確認用スクリプト）

### 実装予定
- 社員管理API
- 休暇申請API
- 休暇申請の承認・却下
- 入力値・業務ルールの検証
- pytestによる自動テスト

## プロジェクト構成

- `main.py`：FastAPIアプリ
- `database.py`：DB接続設定
- `orm_models.py`：SQLAlchemy ORMモデル
- `schemas.py`：Pydanticモデル
- `routers/`：APIエンドポイント
- `services/`：業務ロジック
- `tests/`：自動テスト

## 開発状況

開発中。2026年12月25日の完成を目標としています。

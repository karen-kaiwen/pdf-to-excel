# PDF 表格轉 Excel 工具

將含有表格的 PDF 檔案，自動轉換為 Excel 檔案。每一頁 PDF 會對應 Excel 中的一個工作表（sheet）。

---

## 環境需求

- Python 3.8 以上版本
- 需安裝以下套件（第一次使用前執行一次）：

```bash
pip install pdfplumber openpyxl pandas
```

---

## 使用方式

### 基本用法

```bash
python pdf_to_excel.py 你的檔案.pdf
```

輸出檔案會自動產生在同一個資料夾，檔名與 PDF 相同，副檔名改為 `.xlsx`。

### 自訂輸出檔名

```bash
python pdf_to_excel.py 你的檔案.pdf 輸出結果.xlsx
```

### 檔案在桌面的情況

**Windows：**
```bash
python pdf_to_excel.py C:\Users\你的帳號\Desktop\檔案.pdf
```

**Mac：**
```bash
python pdf_to_excel.py ~/Desktop/檔案.pdf
```

---

## 輸出說明

| 情況 | Excel 結果 |
|------|-----------|
| 該頁有一個表格 | 直接寫入該頁 sheet |
| 該頁有多個表格 | 垂直堆疊，中間以空白列分隔 |
| 該頁沒有偵測到表格 | 寫入提示文字「此頁無偵測到表格」|

---

## 注意事項

- 本工具適用於 **有格線的結構化表格**；若表格以空白對齊（無框線），擷取結果可能不完整。
- PDF 若有密碼保護，需先移除密碼才能使用。
- 掃描版 PDF（影像型）無法直接使用，需先進行 OCR 處理。

---

## 執行範例

```
讀取 PDF：report.pdf
共 3 頁
  第 1 頁：1 個表格，12 列資料
  第 2 頁：2 個表格，8 列資料
  第 3 頁：無表格

完成！輸出檔案：report.xlsx
```

# FF Mod Menu iOS

Dự án giao diện Mod Menu nổi cho iOS tương thích với ESign, được thiết kế để build tự động thông qua GitHub Actions hoặc thủ công bằng XcodeGen.

## Yêu cầu
- macOS hoặc GitHub Actions
- XcodeGen (`brew install xcodegen`)

## Hướng dẫn build thủ công
1. Chạy lệnh tạo project từ file cấu hình:
   ```bash
   xcodegen generate
   ```
2. Mở file project vừa tạo và build ứng dụng hoặc dùng GitHub Actions trong tab Actions của kho lưu trữ để tải về file IPA chưa ký.
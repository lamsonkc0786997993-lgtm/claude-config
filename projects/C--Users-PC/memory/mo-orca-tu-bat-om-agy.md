---
name: mo-orca-tu-bat-om-agy
description: Máy bàn - shortcut Orca chạy Scripts\mo-orca.ps1 để tự bật Om và mở ô agy/agy2; cách hoàn tác
metadata:
  node_type: memory
  type: project
  originSessionId: 3d682325-a6ba-4cfa-80bd-93e304b387d0
  modified: 2026-12-02T19:19:56.598Z
---

2026-12-03, user yêu cầu mặc định: mở Orca thì tự bật Om và mở sẵn agy + agy2. Chỉ làm trên máy bàn (user Admin).

- Script `C:\Users\Admin\Scripts\mo-orca.ps1` (ASCII, có `-DryRun`), log `mo-orca.log` cạnh nó.
- Shortcut Orca trên Desktop và Start Menu trỏ vào script; bản gốc ở `C:\Users\Admin\Scripts\orca-shortcut-goc\`, chép đè lại là hoàn tác.
- Om trên máy bàn là gói npm global `omniroute` (không phải mã nguồn như laptop), cổng 20128. Xem [[omniroute-nickname-om]].
- Chưa thử khởi động lạnh (lúc làm thì Orca và Om đang chạy). Cập nhật Orca có thể ghi đè shortcut.

Liên quan [[agy-khung-ben-phai-orca]].

**Cập nhật 2026-12-03 (máy bàn) - phím tắt + ô claude:**
- (Đã đổi 2026-12-03: ANTHROPIC_BASE_URL + AUTH_TOKEN đã lưu vào biến môi trường User, nên phiên thường mở sau đó cũng qua Om; token không để trong settings.json vì thư mục .claude đồng bộ GitHub.) Trước đó: phiên Claude Code thường (settings.json chỉ có `model`, không có `ANTHROPIC_BASE_URL`) đi thẳng Claude thật, KHÔNG qua Om; user phàn nàn việc này. Muốn qua Om phải mở bằng `C:\Users\Admin\Scripts\claude-omniroute.ps1` (bật Om nếu chưa chạy, rồi `omniroute run claude`). Trong phiên đó đừng gõ `/model`.
- Desktop shortcut **Claude Code (Om)** = Ctrl+Alt+O → claude-omniroute.ps1; shortcut **Orca** = Ctrl+Alt+R → mo-orca.ps1 (user chọn R vì O đã dùng). Chưa bấm thử phím; nếu không phản ứng thì đăng xuất/đăng nhập. Không có AutoHotkey/PowerToys trên máy bàn.
- 2026-12-03: user bảo cho Om mở trong Orca thay vì cửa sổ ngoài. mo-orca.ps1 giờ tạo ô `om` (chạy `omniroute`) trước agy/agy2; nếu Om đang chạy ngoài Orca thì không tạo ô. Bản sao lưu `mo-orca.ps1.bak-truoc-om-pane`. Mới thử -DryRun, chưa thử mở thật.
- 2026-12-03: user đồng ý, mo-orca.ps1 giờ cũng tạo ô `claude` (chạy claude-omniroute.ps1) sau ô om, trước agy; ô claude đã có sẵn thì giữ nguyên. Sao lưu `mo-orca.ps1.bak-truoc-claude-pane`.
- 2026-12-03: ô `om` mở ở TAB MỚI riêng (terminal create, không split) để khỏi chiếm diện tích; claude/agy/agy2 vẫn chung một tab. Om phải lên trước claude vì claude-omniroute.ps1 tự bật Om ngoài nếu chưa chạy. Sao lưu `mo-orca.ps1.bak-truoc-om-tab`. Chưa thử mở thật.
- Orca tự mở thêm 1 ô PowerShell trống mặc định (không do script tạo), đóng được bằng ✕.
- Orca workspace `~` (C:\Users\Admin) được ghim; đã tạo tay thêm ô `claude` (chạy claude-omniroute.ps1) cạnh agy/agy2, và `mo-orca.ps1` đã được sửa để tự tạo ô claude (xem dòng trên).
- 2026-12-03: user bảo tắt Om cũ rồi mở lại Orca để thử khởi động lạnh. Đã chạy script nền một lần `Scripts\thu-khoi-dong-lai.ps1` (tắt Om + cmd cha, đóng Orca, chạy mo-orca.ps1); phiên đang chạy bị đứt. Kết quả đọc ở `Scripts\thu-khoi-dong-lai.log` và `mo-orca.log`; chưa biết thành công hay không. Kiểm tra: tab `om` riêng có Om chạy, ô `claude` lên, không có cửa sổ Om thu nhỏ ngoài. Xong thì xoá thu-khoi-dong-lai.ps1. Tắt Orca không tắt Om nếu Om chạy ngoài (Om không phải con của Orca).

**2026-12-03 (máy bàn) - đã chạy thật, user xác nhận 4 ô lên đủ:** om (tab riêng) + claude/agy/agy2 (tab chính). mo-orca.ps1 nay đọc màn hình thật (`orca terminal read`, dòng cuối `PS ...>`) để biết ô nào trống rồi `terminal send` lệnh vào; `preview` của `terminal list` giữ chữ cũ nên không tin được. Om ngoài Orca có tiến trình bọc (cmd -> node) tự bật lại: muốn tắt phải `taskkill /T` cả cây. Cửa sổ Orca nằm ở màn hình trái (toạ độ ảo âm). Chưa thử khởi động lạnh hoàn toàn.

**2026-12-03 (máy bàn) - lỗi ô agy bị bỏ trống sau khởi động lúc 02:41:** mo-orca.ps1 đọc ô agy khi ô còn đang khôi phục (chưa có dấu nhắc `PS`) nên ghi "agy pane busy, left as is" rồi bỏ qua; vài giây sau ô hiện `PS>` trống. Đã sửa: đọc lại tối đa ~20 giây, chỉ coi là bận nếu vẫn không thấy dấu nhắc (ô chạy app thật sẽ chờ ~20s trước khi bỏ qua, mở Orca hơi chậm). Sao lưu `mo-orca.ps1.bak-truoc-retry-doc`. CHƯA thử mở lại Orca; nếu agy vẫn không tự lên thì đọc `mo-orca.log`.

**2026-12-03 (máy bàn) - tăng tốc mở Orca:** user muốn mở 2 agy nhanh nhất có thể. mo-orca.ps1 bỏ chờ cố định 10s, chuyển sang hỏi liên tục: chờ Orca sẵn sàng 0,5s; chờ ô khôi phục dừng ngay khi thấy đủ 3 ô claude/agy/agy2 (hoặc số ô không đổi ~3s); đọc ô chưa có `PS` mỗi 0,5s (tối đa ~20s); chờ Om cổng 20128 mỗi 0,25s. Chỉ chạy -DryRun, CHƯA đo thời gian thật. Sao lưu `mo-orca.ps1.bak-truoc-tang-toc`. Lần mở Orca tới (Ctrl+Alt+R) nếu ô nào bỏ trống thì đọc `mo-orca.log`.

**2026-12-03 (máy bàn) - agy/agy2 mở chậm → chờ song song:** nguyên nhân: chờ lần lượt từng ô (tối đa ~20s/ô); ô agy cần >20s mới hiện `PS>` nên log 02:43:24 ghi "agy pane busy, left as is" và agy không tự lên; agy2 phải đợi sau agy. Đã sửa mo-orca.ps1: gom các ô cần gõ lệnh, kiểm tra tất cả cùng lúc, ô nào hiện `PS>` trước thì gõ ngay; chờ tối đa 45s cho cả nhóm. Sao lưu `mo-orca.ps1.bak-truoc-song-song`. -DryRun chạy được. Phần Antigravity tự nạp xong nằm ngoài script. Đang đo thời gian mở thật bằng script nền đóng Orca rồi mở lại (đọc `Scripts\do-mo-orca.log` = tổng thời gian, `mo-orca.log` = giờ gõ từng ô); lần chạy đầu không khởi động được, đã chạy lại; phiên có thể đứt, khi user quay lại thì đọc log báo thời gian. Xong thì xoá script đo.

**2026-12-03 (máy bàn) - nguyên nhân thật agy 1 không tự lên:** ô agy2 có tên tab là "agy" nên mo-orca.ps1 (tìm ô theo tên tab) nhầm agy2 là ô agy và bỏ qua ô agy thật; lệnh `agy` không bao giờ được gõ vào ô agy → ô trống ở `PS>`. Các lần "agy pane busy" trước phần lớn do lỗi này, không phải do chờ lâu. Đã sửa: khớp theo `paneTitle` trước, chỉ dùng tên tab khi ô không có tên. Sao lưu `mo-orca.ps1.bak-truoc-sua-nham-ô`. User muốn agy 1 lên trong ~5s; script gõ lệnh ngay khi thấy `PS>` (thường 2-3s sau khi Orca sẵn sàng), phần Antigravity tự nạp nằm ngoài script. Đang chạy lại script đo nền (`do-mo-orca.log`), phiên đứt; khi user quay lại thì đọc log báo số liệu rồi xoá script đo.

**2026-12-03 (máy bàn) - kết quả đo + gửi lệnh song song:** đo lạnh gần nhất (do-mo-orca.log): claude/agy lên 13,4s, agy2 15,6s, cả 3 ô sẵn sàng 15,6s (trước đó các ô cách nhau 40s+). Orca tự khởi động ~9s, script không rút ngắn được. User đồng ý cách 1+2: mo-orca.ps1 đọc cả 3 ô cùng lúc rồi gửi lệnh vào ô rảnh, khoảng chờ Orca sẵn sàng 500ms→150ms (tối đa vẫn 60s); sao lưu `mo-orca.ps1.bak-truoc-gui-song-song-2`. Ước tính còn ~11-12s. Cách 3 (mở sẵn Orca lúc đăng nhập Windows, còn ~4-5s) CHƯA làm vì tốn RAM nền, máy bàn đang tối ưu RAM; chỉ làm nếu user đồng ý. User bảo đo lại (đóng Orca rồi mở lại bằng do-mo-orca.ps1); chưa có số đo bản mới. Luôn hỏi trước khi đóng Orca.

**2026-12-03 (máy bàn) - số đo bản gửi song song (do-mo-orca.log 02:56):** agy+agy2 lên 12,3s, claude 14,5s, cả 3 sẵn sàng 14,5s (bản trước 15,6s). Orca tự khởi động ~9-10s chiếm phần lớn; mo-orca.log: Orca sẵn sàng ~02:56:34, gõ cả 3 ô trong 02:56:35 (≤1s). Lần đo này Om chạy ngoài Orca nên không tạo ô om. Script đo do-mo-orca.ps1 chưa xoá.

**2026-12-03: user từ chối cách 3** (mở sẵn Orca lúc đăng nhập) vì nhiều lúc mở máy không dùng tới; đừng đề xuất lại. Tốc độ mở hiện tại (~14,5s) là chấp nhận được. Script đo và log đã xoá.

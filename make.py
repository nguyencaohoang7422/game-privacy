"""Writes the privacy pages.  python make.py"""
DEV = 'Hoang Nguyen SWE'
GAMES = [('arrow-gem-burst', 'Arrow Gem Burst', 'com.hoangnguyenswe.arrowburst', 'your run, your best level and score, and your settings'),
         ('overtime-elevator', 'Overtime Elevator', 'com.hoangnguyenswe.overtimeelevator', 'your best shift and score, your settings and whether you have seen the tutorial'),
         ('ricochet-vault', 'Ricochet Vault', 'com.hoangnguyenswe.ricochetvault', 'your run, your records and your settings'),
         ('gem-slice-fit', 'Gem Slice Fit', 'com.hoangnguyenswe.gemslicefit', 'your solved puzzles, stars, daily streak and your settings')]
STYLE = '<style>body{max-width:720px;margin:0 auto;padding:24px 18px 64px;font:16px/1.65 system-ui,sans-serif;color:#222;background:#fff}h1{font-size:1.6em;line-height:1.3}h2{font-size:1.15em;margin-top:1.8em}a{color:#1559c7}@media(prefers-color-scheme:dark){body{color:#e6e6ee;background:#14161f}a{color:#8ab4ff}}</style>'

def page(title, body):
    return '<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n<title>%s</title>\n%s\n</head>\n<body>\n%s\n</body>\n</html>\n' % (title, STYLE, body)

for slug, name, package, saved in GAMES:
    body = f'''<h1>Privacy Policy — {name}</h1>
<p>Developer: {DEV}<br>Android package: <code>{package}</code><br>Effective date: 31 December 2026</p>
<p><a href="#vi">Tiếng Việt</a></p>
<h2>Summary</h2>
<p>{name} is an offline game. It does not collect, send, sell or share any personal data.</p>
<h2>What the game stores</h2>
<p>To let you carry on where you left off, the game saves {saved} in its private storage on your own device. This information never leaves your device through the game. Uninstalling the game, or clearing its data in Android settings, deletes it.</p>
<h2>Permissions</h2>
<p>The only permission is <b>vibration</b>, used for feedback while you play. You can switch it off in the game. The game has no permission to use the internet.</p>
<h2>Advertising and analytics</h2>
<p>This version contains no advertising, analytics or tracking software. Some screens are placeholders for advertisements; they load nothing and collect nothing. If real advertising is added, this policy will be updated before that version is released.</p>
<h2>Children</h2>
<p>The game asks nobody for personal information, children included.</p>
<h2>Changes</h2>
<p>Changes to this policy are published on this page with a new effective date.</p>
<h2>Contact</h2>
<p>Write to the developer email shown on the game's Google Play page.</p>
<hr>
<h2 id="vi">Tiếng Việt</h2>
<p>{name} là game chơi ngoại tuyến, <b>không thu thập, không gửi đi, không bán và không chia sẻ dữ liệu cá nhân</b>.</p>
<p>Tiến trình chơi và cài đặt chỉ được lưu trong bộ nhớ riêng của game trên máy bạn; gỡ game hoặc xoá dữ liệu ứng dụng là mất. Game chỉ xin quyền rung và không có quyền dùng internet. Bản này không có phần mềm quảng cáo, phân tích hay theo dõi; các màn "quảng cáo" chỉ là màn thay thế. Nếu sau này thêm quảng cáo thật, chính sách sẽ được cập nhật trước khi phát hành.</p>
<p>Liên hệ: email của nhà phát triển ghi trên trang Google Play của game.</p>'''
    import os
    os.makedirs(slug, exist_ok=True)
    open(slug + '/index.html', 'w', encoding='utf-8', newline='\n').write(page('Privacy Policy — ' + name, body))

links = ''.join(f'<li><a href="{slug}/">{name}</a></li>' for slug, name, _, _ in GAMES)
open('index.html', 'w', encoding='utf-8', newline='\n').write(page('Privacy policies — ' + DEV, f'<h1>Privacy policies — {DEV}</h1><ul>{links}</ul>'))

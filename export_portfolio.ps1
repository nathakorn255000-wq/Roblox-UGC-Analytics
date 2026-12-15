# Windows source renderer: 2480 x 3508 pixels, 300 DPI (A4 portrait).
Add-Type -AssemblyName System.Drawing
$ErrorActionPreference = "Stop"
$root = $PSScriptRoot
$exports = Join-Path $root "exports"
New-Item -ItemType Directory -Force $exports | Out-Null
$bmp = New-Object System.Drawing.Bitmap 2480,3508
$bmp.SetResolution(300,300)
$g = [System.Drawing.Graphics]::FromImage($bmp)
$g.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::AntiAlias
$g.TextRenderingHint = [System.Drawing.Text.TextRenderingHint]::AntiAliasGridFit
function B([string]$hex) { return [System.Drawing.SolidBrush]::new([System.Drawing.ColorTranslator]::FromHtml($hex)) }
function Rect([int]$x,[int]$y,[int]$w,[int]$h,[string]$color) { $brush=B $color; $g.FillRectangle($brush,$x,$y,$w,$h);$brush.Dispose() }
function T([string]$text,[int]$x,[int]$y,[int]$size,[string]$color,[bool]$bold=$false,[string]$font="Tahoma") {
  $style = if($bold){[System.Drawing.FontStyle]::Bold}else{[System.Drawing.FontStyle]::Regular}
  $f=[System.Drawing.Font]::new($font,$size,$style,[System.Drawing.GraphicsUnit]::Pixel)
  $brush=B $color; $g.DrawString($text,$f,$brush,[float]$x,[float]$y);$brush.Dispose();$f.Dispose()
}
function Line([int]$x,[int]$y,[int]$w,[string]$color) {Rect $x $y $w 3 $color}
$navy="#101B35";$purple="#6849D7";$blue="#247CE5";$muted="#52617A";$white="#FFFFFF";$ice="#F2F5FB";$ink="#192641";$green="#187E68"
$g.Clear([System.Drawing.ColorTranslator]::FromHtml("#FFFFFF"))
# Header
Rect 0 0 2480 575 $navy
Rect 110 100 14 320 "#8B78FF"
T "TCAS70 PORTFOLIO  |  DATA SCIENCE & INNOVATION" 160 80 42 "#A8B6D4" $true
T "DATA ANALYTICS & CODING" 150 163 92 $white $true
T "Roblox UGC Business Analytics" 155 285 66 "#A89AFF" $true
T "มหาวิทยาลัยธรรมศาสตร์ ศูนย์รังสิต  •  โครงการวิเคราะห์ธุรกิจจากข้อมูลจริง" 155 396 43 $white
# Objective
T "PROJECT OBJECTIVE" 128 635 49 $purple $true
T "นำ Python และการวิเคราะห์ข้อมูลมาประยุกต์ใช้กับธุรกิจ Roblox UGC ที่มีการขายจริง" 128 705 42 $ink
T "เพื่อเข้าใจรายได้ ยอดขาย การกระจุกตัวของสินค้า และโอกาสทางตลาดต่างประเทศ" 128 765 42 $ink
# KPI cards
$cards=@(
@("TOTAL REVENUE","121,479","Robux  |  -17.3%"),
@("UNITS SOLD","6,874","หน่วย  |  -16.4%"),
@("LISTED PRODUCTS","48","เห็นรายละเอียด 10 รายการ"),
@("BEST-SELLING ITEM","Miku","3,176 หน่วย"),
@("COMMUNITY VISITS","2,249","ครั้ง"),
@("UNIQUE VISITORS","975","ผู้ใช้งาน")
)
for ($i=0;$i -lt 6;$i++) {
  $x=128+($i%3)*752;$y=860+[math]::Floor($i/3)*230
  Rect $x $y 720 205 $ice
  Rect $x $y 720 7 $purple
  T $cards[$i][0] ($x+23) ($y+23) 31 $muted $true
  T $cards[$i][1] ($x+22) ($y+62) 64 $navy $true
  T $cards[$i][2] ($x+23) ($y+150) 32 $muted
}
# Data visualization: two intentional compact charts
T "DATA VISUALIZATION" 128 1370 49 $purple $true
Line 128 1432 2224 "#D9E1EF"
T "Revenue concentration" 128 1460 46 $ink $true
T "Miku vs. all other products" 128 1518 32 $muted
# Horizontal share bar
Rect 145 1587 1020 74 "#DCE4F4"
Rect 145 1587 ([int](1020*0.4683443229)) 74 $purple
T "46.83%" 160 1593 43 $white $true
T "53.17%" 700 1593 43 $ink $true
Rect 145 1690 24 24 $purple
T "Miku (56,894 Robux)" 185 1678 37 $ink
Rect 145 1745 24 24 "#DCE4F4"
T "Other products (64,585 Robux)" 185 1733 37 $ink
T "Top 3 visible items: 59.89% of total revenue" 145 1808 34 $blue $true
# Growth right
T "Sales growth | visible products" 1275 1460 44 $ink $true
$grow=@(@("Mejiro McQueen Hair",381.3),@("Tokai Teio Hair",377.9),@("Miku",-34.9))
for($i=0;$i -lt $grow.Count;$i++){
 $y=1535+$i*115; $val=[double]$grow[$i][1]
 T $grow[$i][0] 1275 $y 35 $ink $true
 $pct=if($val -gt 0){"+$val%"}else{"$val%"}
 T $pct 2110 $y 36 $(if($val -gt 0){$green}else{"#BB2F55"}) $true
 Rect 1275 ($y+52) 935 28 "#E5EAF3"
 if($val -ge 0){ Rect 1430 ($y+52) ([int](780*$val/400)) 28 $green } else { $bw=[int](780*[math]::Abs($val)/400); Rect (1430-$bw) ($y+52) $bw 28 "#BB2F55" }; Rect 1428 ($y+47) 3 38 "#8996AC"
}
# Findings
Line 128 1908 2224 "#D9E1EF"
T "ANALYTICAL FINDINGS" 128 1946 49 $purple $true
T "• Miku ทำรายได้ 46.83% ของยอดรวม แต่ยอดขายลดลง 34.9% จึงควรติดตามความเสี่ยง" 128 2015 40 $ink
T "• Mejiro McQueen Hair และ Tokai Teio Hair เติบโตสูงในกลุ่มที่เห็น ควรศึกษาปัจจัยเพิ่มเติม" 128 2073 40 $ink
T "• สหรัฐฯ มีสัดส่วน 39.6% ในข้อมูลประเทศของ Miku เท่านั้น ไม่ใช่ยอดขายหรือรายได้ทั้งธุรกิจ" 128 2131 40 $ink
T "• รายได้เฉลี่ยต่อหน่วยขาย 17.67 Robux (ไม่ใช่กำไร) และยังไม่มีข้อมูลเพียงพอสำหรับการทำนาย" 128 2189 40 $ink
# Code box
T "PYTHON IMPLEMENTATION" 128 2300 49 $purple $true
Rect 128 2368 2224 400 $navy
T "import pandas as pd" 170 2403 43 "#A89AFF" $true "Consolas"
T 'df = pd.read_csv("data/product_sales.csv")' 170 2463 43 $white $false "Consolas"
T '# Denominator = total reported business revenue' 170 2523 40 "#86DDBF" $false "Consolas"
T 'df["share_pct"] = df["revenue_robux"] / 121479 * 100' 170 2583 43 $white $false "Consolas"
T 'print(df.sort_values("share_pct", ascending=False))' 170 2643 40 $white $false "Consolas"
T "อ่าน CSV เป็นตาราง คำนวณสัดส่วนต่อรายได้ทั้งธุรกิจ แล้วเรียงจากมากไปน้อย" 128 2794 40 $ink
# Stack/disclosures
T "TECHNOLOGY STACK" 128 2884 43 $purple $true
T "Python  •  Pandas  •  NumPy  •  Matplotlib  •  Plotly  •  Streamlit  •  CSV  •  Git" 128 2943 37 $ink $true
Line 128 3020 2224 "#D9E1EF"
T "AI ASSISTANCE & DATA SOURCE" 128 3055 43 $purple $true
T "ใช้ AI ช่วยตรวจข้อมูล ออกแบบโค้ด Dashboard และเอกสาร ผู้สมัครต้องศึกษาและทดลองรันด้วยตนเอง" 128 3115 37 $ink
T "แหล่งข้อมูล: Roblox Creator Analytics (ภาพ 4 ภาพ)  •  10 จาก 48 รายการที่เห็นข้อมูลรายสินค้า" 128 3170 37 $ink
T "ช่วงวันที่ยังไม่ชัดเจน ไม่สร้างข้อมูลรายวันหรือรายละเอียดของอีก 38 สินค้า และไม่สรุปเหตุและผลจากกราฟ" 128 3225 37 $ink
Rect 0 3395 2480 113 $navy
T "REAL BUSINESS DATA  /  DESCRIPTIVE ANALYTICS  /  TCAS70" 128 3427 34 "#C6D3EC" $true
$g.Dispose()
$bmp.Save((Join-Path $exports "portfolio_a4.png"),[System.Drawing.Imaging.ImageFormat]::Png)
$bmp.Dispose()
Write-Output "Generated portfolio_a4.png (A4 300 dpi)"




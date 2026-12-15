# DATA ANALYTICS & CODING
## Roblox UGC Business Analytics

### Project Objective
ศึกษาการนำ Data Analytics และ Python มาประยุกต์กับธุรกิจ Roblox UGC ที่มีการขายจริง เพื่อประเมินยอดขาย รายได้ ความกระจุกตัวของรายได้ และข้อมูลตลาดต่างประเทศของสินค้า Miku

### Business Statistics
- รายได้ที่แพลตฟอร์มแสดง: 121,479 Robux (เปลี่ยนแปลง -17.3%)
- ขายได้ 6,874 หน่วย (เปลี่ยนแปลง -16.4%)
- สินค้าในตาราง 48 รายการ แต่เห็นรายละเอียด 10 รายการ
- สินค้าขายดีที่สุด Miku: 3,176 หน่วย และ 56,894 Robux
- Community visits 2,249; unique visitors 975

### Analytical Findings
- Miku มีสัดส่วนรายได้ 46.83% ของยอดรวม; ยอดขายลดลง 34.9%
- สินค้ารายได้สูงสุด 3 รายการในตารางรวม 59.89% ของรายได้ทั้งหมด
- Mejiro McQueen Hair และ Tokai Teio Hair มียอดขายเติบโต +381.3% และ +377.9% ตามลำดับในช่วงเทียบที่ระบบแสดง
- ตัวเลขเฉลี่ยทั้งธุรกิจ 17.67 Robux ต่อหน่วยขาย ไม่ใช่กำไร
- สหรัฐฯ มีสัดส่วน 39.6% ของ Country breakdown ของ Miku ไม่ใช่รายได้ทั้งธุรกิจ; ตัวชี้วัดที่ใช้แจกแจงประเทศไม่ได้ระบุ

### Technology
Python, Pandas, NumPy, Matplotlib, Plotly, Streamlit, CSV, Git-compatible repository.

### Python Example
```python
import pandas as pd
df = pd.read_csv("data/product_sales.csv")
df["share_pct"] = df["revenue_robux"] / 121479 * 100
print(df.sort_values("share_pct", ascending=False))
```

### AI Assistance Disclosure
ใช้ AI ช่วยตรวจข้อมูลจากภาพ ออกแบบโค้ด Dashboard กราฟ และเอกสาร ผู้สมัครเป็นผู้ดำเนินธุรกิจจริงและควรเรียนรู้ ทดลองรัน และตรวจสอบสูตรด้วยตนเองก่อนสัมภาษณ์ ไม่อ้างว่าเขียนโค้ดทั้งหมดเอง

### Data Source & Limitations
Roblox Creator Analytics (4 ภาพจากผู้ดำเนินธุรกิจ) ช่วงวันที่คลุมเครือ จึงไม่ยืนยันว่ายอดทั้งหมดเป็น 90 วัน ไม่สร้างข้อมูลรายวันหรือข้อมูลของสินค้าอีก 38 รายการ และไม่ทำนายยอดขายด้วย ML จากข้อมูลไม่เพียงพอ


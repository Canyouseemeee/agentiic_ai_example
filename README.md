# 🚀 Flutter Multi-Agent System (BLoC & Clean Architecture)

ระบบการพัฒนาแอปพลิเคชันด้วย AI Agents ที่แบ่งบทบาทชัดเจนผ่าน Markdown เพื่อควบคุมคุณภาพโค้ดและการออกแบบโครงสร้าง

---

## 🛠️ Workflow & Prompt Templates

ก๊อปปี้ Prompt เหล่านี้ไปใช้ในช่องแชทของ AI IDE (เช่น Cursor หรือ Roo Code) ตามลำดับขั้นตอน:

### 1. 🏛️ ขั้นตอนการวางแผน (Architecture Phase)
**เป้าหมาย:** ให้ AI วิเคราะห์โครงสร้างและวางแผนก่อนเขียนโค้ด
> **Prompt:**
> "Refer to `.agent_configs/architect.md`. I want to [ระบุฟีเจอร์ที่ต้องการสร้าง]. 
> Please review `@lib` and `@pubspec.yaml`, then provide a detailed implementation plan. 
> Ensure the design follows our BLoC pattern and uses `BaseState`/`BaseEvent` from `lib/core/common/bloc/`."

### 2. 💻 ขั้นตอนการเขียนโค้ด (Development Phase)
**เป้าหมาย:** สั่งให้ AI ลงมือสร้างไฟล์จริงตามแผนที่ตกลงกันไว้
> **Prompt:**
> "Acting as `.agent_configs/developer.md`, implement the approved plan. 
> Create all necessary BLoC, Data, and Presentation files. 
> Use `Failure` classes from `lib/core/errors/failures.dart` for error handling. 
> Write full implementation, no placeholders."

### 3. 🔍 ขั้นตอนการตรวจสอบ (QA & Review Phase)
**เป้าหมาย:** ตรวจสอบความถูกต้องและเก็บรายละเอียด
> **Prompt:**
> "Refer to `.agent_configs/qa_tester.md`. Review the implemented code for any bugs, missing `Equatable` props, or architectural violations. Fix any issues found immediately."

---

## 📜 กฎเหล็กประจำโปรเจกต์ (Core Rules)
- **State Management:** ต้องใช้ `flutter_bloc` เท่านั้น
- **Base Classes:** ทุก Bloc ต้องสืบทอดจาก `BaseEvent` และ `BaseState`
- **Error Handling:** ห้ามใช้ `String` สำหรับ Error โดยตรง ให้ใช้ `Failure` classes เสมอ
- **Immutability:** ทุก State และ Model ต้องใช้ `Equatable` เพื่อประสิทธิภาพสูงสุด

---

## 📂 โครงสร้างไฟล์ที่สำคัญ (Context Map)
เมื่อสั่งงาน AI คุณสามารถอ้างอิงไฟล์เหล่านี้เพื่อให้ AI เข้าใจบริบทได้เร็วขึ้น:
- `lib/core/common/bloc/base_bloc_state.dart`: โครงสร้างพื้นฐานของ BLoC
- `lib/core/errors/failures.dart`: มาตรฐานการจัดการ Error
- `.agent_configs/`: ไฟล์ตั้งค่าความฉลาดของ Agent แต่ละตัว
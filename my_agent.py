import os
from typing import TypedDict, List
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.graph import StateGraph, END
import google.generativeai as genai
# 1. ตั้งค่า API Key และ Model (ใช้ Flash เพราะฟรีและเร็ว)
os.environ["GOOGLE_API_KEY"] = "AIzaSyA3_CXnXKPMSXBgmGmqPvzON5Avez8_FY4"
genai.configure(api_key=os.environ["GOOGLE_API_KEY"])
llm = ChatGoogleGenerativeAI(model="models/gemini-2.5-flash",version="v1", temperature=0)

try:
    for m in genai.list_models():
        if 'generateContent' in m.supported_generation_methods:
            print(f"✅ คุณใช้ชื่อนี้ได้: {m.name}")
except Exception as e:
    print(f"❌ เกิดข้อผิดพลาด: {e}")

# 2. นิยามโครงสร้างข้อมูล (State)
class AgentState(TypedDict):
    task: str
    plan: str
    code: str
    file_path: str
    status: str

# --- TOOLS: ฟังก์ชันสำหรับจัดการไฟล์จริงในเครื่อง ---
def read_project_file(path: str):
    try:
        with open(path, 'r', encoding='utf-8') as f:
            return f.read()
    except:
        return "ไม่พบไฟล์ หรือไฟล์ว่างเปล่า"

def write_project_file(path: str, content: str):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    return f"บันทึกไฟล์ {path} เรียบร้อย"

# --- NODES: นิยาม Agent แต่ละตัว ---

def architect_node(state: AgentState):
    print("🤖 Architect: กำลังออกแบบโครงสร้างไฟล์...")
    prompt = f"""คุณคือ Flutter Architect ออกแบบโครงสร้างไฟล์สำหรับงานนี้: {state['task']}
    จงระบุ 'Path ของไฟล์' ที่ต้องสร้างหรือแก้ไขเพียงไฟล์เดียวที่สำคัญที่สุด
    และอธิบายโครงสร้างคร่าวๆ
    ตอบกลับในรูปแบบ: FILE_PATH: [path/to/file.dart] | PLAN: [details]"""
    
    res = llm.invoke(prompt)
    # แยกข้อมูล Path และ Plan แบบง่าย
    content = res.content
    path = content.split("FILE_PATH:")[1].split("|")[0].strip()
    plan = content.split("PLAN:")[1].strip()
    
    return {"file_path": path, "plan": plan, "status": "coding"}

def developer_node(state: AgentState):
    print(f"💻 Developer: กำลังเขียนโค้ดลงไฟล์ {state['file_path']}...")
    # อ่านโค้ดเดิม (ถ้ามี) เพื่อเขียนต่อ
    existing_code = read_project_file(state['file_path'])
    
    prompt = f"""คุณคือ Senior Flutter Dev จงเขียนโค้ด Dart สำหรับไฟล์ {state['file_path']}
    ตามแผนนี้: {state['plan']}
    โค้ดเดิมที่มี: {existing_code}
    จงตอบเฉพาะ 'Code' เท่านั้น ห้ามมีคำอธิบายอื่น"""
    
    res = llm.invoke(prompt)
    new_code = res.content.replace("```dart", "").replace("```", "").strip()
    
    # เขียนไฟล์ลงเครื่องจริง
    write_project_file(state['file_path'], new_code)
    
    return {"code": new_code, "status": "done"}

# --- สร้าง Graph Workflow ---
workflow = StateGraph(AgentState)

# เพิ่ม Node เข้าไปในระบบ
workflow.add_node("architect", architect_node)
workflow.add_node("developer", developer_node)

# ลากเส้นเชื่อมงาน
workflow.set_entry_point("architect")
workflow.add_edge("architect", "developer")
workflow.add_edge("developer", END)

# Compile
app = workflow.compile()

# --- เริ่มรันใช้งาน ---
if __name__ == "__main__":
    user_input = "สร้าง Flutter Model สำหรับ User ที่มีชื่อ อายุ และอีเมล พร้อมฟังก์ชัน toJson"
    
    print(f"🚀 เริ่มต้นงาน: {user_input}")
    result = app.invoke({"task": user_input, "status": "starting"})
    
    print("\n✅ งานเสร็จสิ้น!")
    print(f"ไฟล์ถูกสร้างที่: {result['file_path']}")
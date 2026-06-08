"""
1. Dictionary employee gồm các key:
- employee_id
- full_name
- department
- status

2. Dòng:
employee_id = employee[0] gây lỗi vì dictionary không truy cập dữ liệu bằng index như list.
Dictionary chỉ truy cập bằng key nên Python sẽ báo:
KeyError: 0

3. Muốn lấy mã nhân viên cần dùng:
employee["employee_id"]

4. Dòng:
full_name = employee["name"]
gây lỗi vì trong dictionary không tồn tại key "name"
Key đúng là "full_name"

5. Muốn lấy họ tên nhân viên cần dùng:
employee["full_name"]

6. Dòng:
employee["employee_status"] = "official"
không cập nhật trạng thái hiện có mà tạo thêm một key mới là "employee_status"
Muốn cập nhật trạng thái nhân viên phải sử dụng key: "status"

7. Dòng:
employee.append("base_salary", 15000000) gây lỗi vì dictionary không có phương thức append() append() chỉ dùng cho list
Muốn thêm lương cơ bản cần tạo key mới: employee["base_salary"] = 15000000

8. Dòng:
del employee["team"] gây lỗi vì dictionary không tồn tại key "team"
Thông tin phòng ban đang được lưu trong key: "department"
Muốn xóa phòng ban cần dùng: del employee["department"]
"""

employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}
employee_id = employee["employee_id"]
full_name = employee["full_name"]
employee["status"] = "official"
employee["base_salary"] = 15000000
del employee["department"]
print("Mã nhân viên:", employee_id)
print("Họ tên nhân viên:", full_name)
print("Thông tin nhân viên sau xử lý:", employee)
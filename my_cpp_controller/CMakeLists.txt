cmake_minimum_required(VERSION 3.8)
project(my_cpp_controller)

# Derleyici ayarlari (standart)
if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

# 1. Gerekli paketleri bul
find_package(ament_cmake REQUIRED)
find_package(rclcpp REQUIRED)
find_package(my_interfaces REQUIRED) # Senin mesaj paketin

# --- ASIL OLAY BURADA BAŞLIYOR (if BUILD_TESTING'in ÜSTÜNDE OLMALI) ---

# 2. Executable'lari (calistirilabilir dosyalari) olustur
# Once bunu yazmak zorundasin, yoksa alttaki satir "boyle bir sey yok" der.
add_executable(cpp_yayinci src/cpp_publisher.cpp)
add_executable(cpp_dinleyici src/cpp_subscriber.cpp)

# 3. Bagimliliklari ekle
# (rclcpp ve my_interfaces kutuphanelerini kodlara bagliyoruz)
ament_target_dependencies(cpp_yayinci rclcpp my_interfaces)
ament_target_dependencies(cpp_dinleyici rclcpp my_interfaces)

# 4. Yukleme ayarlari (Install)
# Bunu yazmazsan "ros2 run" komutu dosyalari bulamaz!
install(TARGETS
  cpp_yayinci
  cpp_dinleyici
  DESTINATION lib/${PROJECT_NAME})

ament_package()
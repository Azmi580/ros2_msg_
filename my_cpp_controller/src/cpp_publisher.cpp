#include <chrono>
#include <memory>
#include "rclcpp/rclcpp.hpp"
#include "my_interfaces/msg/robot_status.hpp"

using namespace std::chrono_literals;

class CppYayinci : public rclcpp::Node
{
public:
  CppYayinci() : Node("cpp_yayinci_node")
  {
    // Publisher oluşturduk
    publisher_ = this->create_publisher<my_interfaces::msg::RobotStatus>("robot_durumu", 10);
    timer_ = this->create_wall_timer(
      1000ms, std::bind(&CppYayinci::timer_callback, this));
  }

private:
  void timer_callback()
  {
    auto message = my_interfaces::msg::RobotStatus();
    message.id = count_;
    message.status = "C++ Tarafindan Selamlar";
    message.batery_level = 100.0 - count_;

    RCLCPP_INFO(this->get_logger(), "Yolluyorum: ID: %ld, Pil: %.2f", message.id, message.batery_level);
    publisher_->publish(message);
    count_++;
  }
  
  rclcpp::TimerBase::SharedPtr timer_;
  rclcpp::Publisher<my_interfaces::msg::RobotStatus>::SharedPtr publisher_;
  size_t count_ = 0;
};

int main(int argc, char * argv[])
{
  rclcpp::init(argc, argv);
  rclcpp::spin(std::make_shared<CppYayinci>());
  rclcpp::shutdown();
  return 0;
}
#include <memory>
#include "rclcpp/rclcpp.hpp"
#include "my_interfaces/msg/robot_status.hpp"

using std::placeholders::_1;

class CppDinleyici : public rclcpp::Node
{
public:
  CppDinleyici() : Node("cpp_dinleyici_node")
  {

    subscription_ = this->create_subscription<my_interfaces::msg::RobotStatus>(
      "robot_durumu", 10, std::bind(&CppDinleyici::topic_callback, this, _1));
  }

private:
  void topic_callback(const my_interfaces::msg::RobotStatus::SharedPtr msg) const
  {
    RCLCPP_INFO(this->get_logger(), "Duydum: ID: %ld, Mesaj: '%s'", msg->id, msg->status.c_str());
  }
  
  rclcpp::Subscription<my_interfaces::msg::RobotStatus>::SharedPtr subscription_;
};

int main(int argc, char * argv[])
{
  rclcpp::init(argc, argv);
  rclcpp::spin(std::make_shared<CppDinleyici>());
  rclcpp::shutdown();
  return 0;
}
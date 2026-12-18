# ME450 Embedded Systems Homework 4
Author: Karissa Barbu

Simulates a robot in Gazebo and Rviz. An explore node maps the robot's world and drives the robot with Nav2.

## Quickstart
1. Use `ros2 launch nubot_nav manual_explore.launch.xml` to manually control the robot in rviz.
2. Use `ros2 launch nubot_nav explore.launch.xml` to automatically explore the map.
3. Here is a video of the robot when being manually controlled

   https://github.com/user-attachments/assets/e824c9bf-8ded-4847-9d19-fefbd0658de1

4. Here is a video of the robot with autonomous exploration

   https://github.com/user-attachments/assets/0f3986ba-72ec-489a-9a46-8d65fdc53d3d

## Exploration Algorithm
I chose **random exploration**. The `explore` node uses the Nav2 Simple Commander API. 
This is the main loop:
 
1. Look up the robot's position in the `map` frame from tf.
2. Choose some goal 5m (default step size) away heading in a random direction.
3. Get a path from Nav2 that is from the current position to the goal and drive to it.
4. Go back to step 1.

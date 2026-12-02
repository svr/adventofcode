project(day2 LANGUAGES CXX)
add_executable(${PROJECT_NAME}_part1 part1.cpp)
add_executable(${PROJECT_NAME}_part2 part2.cpp)

add_library(${PROJECT_NAME}_utils INTERFACE)
target_link_libraries(${PROJECT_NAME}_part1 PRIVATE ${PROJECT_NAME}_utils)
target_link_libraries(${PROJECT_NAME}_part2 PRIVATE ${PROJECT_NAME}_utils)

configure_file(
    ${CMAKE_SOURCE_DIR}/${PROJECT_NAME}/input
    ${CMAKE_BINARY_DIR}/${PROJECT_NAME}/input
    COPYONLY
)
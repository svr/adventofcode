project(day11 LANGUAGES CXX)
add_executable(${PROJECT_NAME}_part1 part1.cpp)

configure_file(
    ${CMAKE_SOURCE_DIR}/${PROJECT_NAME}/input
    ${CMAKE_BINARY_DIR}/${PROJECT_NAME}/input
    COPYONLY
)
add_executable(part1 part1.cpp)
add_executable(part2 part2.cpp)

configure_file(
    ${CMAKE_SOURCE_DIR}/day1/input
    ${CMAKE_BINARY_DIR}/day1/input
    COPYONLY
)
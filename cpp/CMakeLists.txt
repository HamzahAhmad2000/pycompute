cmake_minimum_required(VERSION 3.15)
project(PyComputePP LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_POSITION_INDEPENDENT_CODE ON)

add_library(compute SHARED compute.cpp)

target_include_directories(compute
    PUBLIC
        ${CMAKE_CURRENT_SOURCE_DIR}
)

target_compile_definitions(compute
    PRIVATE
        COMPUTE_BUILD
)

if(MSVC)
    target_compile_options(compute PRIVATE /W4)
else()
    target_compile_options(compute PRIVATE -Wall -Wextra -Wpedantic)
endif()

set_target_properties(compute PROPERTIES
    OUTPUT_NAME "compute"
)


cmake_minimum_required(VERSION 3.20)
project(Programmation_Efficace LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 23)
set(CMAKE_CXX_STANDARD_REQUIRED ON)


set(SOURCE ex_05.cpp)

add_executable(O0 ${SOURCE})
target_compile_options(O0 PRIVATE -O0)

add_executable(O1 ${SOURCE})
target_compile_options(O1 PRIVATE -O1)

add_executable(O2 ${SOURCE})
target_compile_options(O2 PRIVATE -O2)

add_executable(O3 ${SOURCE})
target_compile_options(O3 PRIVATE -O3)


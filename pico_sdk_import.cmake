# Project-local SDK loader. Include before project().
# Copyright 2020 (c) 2020 Raspberry Pi (Trading) Ltd.
#
# Redistribution and use in source and binary forms, with or without modification, are permitted provided that the
# following conditions are met:
#
# 1. Redistributions of source code must retain the above copyright notice, this list of conditions and the following
# disclaimer.
#
# 2. Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following
# disclaimer in the documentation and/or other materials provided with the distribution.
#
# 3. Neither the name of the copyright holder nor the names of its contributors may be used to endorse or promote products
# derived from this software without specific prior written permission.
#
# THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES,
# INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
# DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL,
# SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR
# SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY,
# WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF
# THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.

# Không dùng SDK từ biến môi trường hoặc từ một checkout trước đó.
set(_local_sdk "${CMAKE_CURRENT_LIST_DIR}/.platform/raspberry-pi-pico/sdk/pico-sdk-master")
if(NOT EXISTS "${_local_sdk}/pico_sdk_init.cmake")
    message(FATAL_ERROR "Missing bundled SDK: ${_local_sdk}/pico_sdk_init.cmake. Restore the SDK from this repository.")
endif()
if(DEFINED TEMPLATE_SDK_ROOT AND NOT "${TEMPLATE_SDK_ROOT}" STREQUAL "${_local_sdk}")
    message(FATAL_ERROR "SDK path changed. Configure in a fresh build directory.")
endif()
if(EXISTS "${CMAKE_BINARY_DIR}/CMakeCache.txt" AND NOT DEFINED TEMPLATE_SDK_ROOT)
    message(FATAL_ERROR "Legacy CMake cache detected. Configure in a fresh build directory.")
endif()
set(TEMPLATE_SDK_ROOT "${_local_sdk}" CACHE INTERNAL "SDK used by this build")
set(PICO_SDK_PATH "${_local_sdk}" CACHE PATH "Bundled Pico SDK" FORCE)
set(PICO_SDK_FETCH_FROM_GIT OFF CACHE BOOL "Never download the Pico SDK" FORCE)
set(FETCHCONTENT_FULLY_DISCONNECTED ON CACHE BOOL "Use local dependencies only" FORCE)
include("${_local_sdk}/pico_sdk_init.cmake")
unset(_local_sdk)

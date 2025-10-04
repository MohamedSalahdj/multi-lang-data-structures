import ctypes


class OurArray:
    def resize(self, source, new_size: int):
        if new_size <= 0 or new_size is None or len(source.contents) == new_size:
            return source.contents

        # Allocate a new array of size new_size
        new_array = (ctypes.c_int * new_size)()

        # Copy contents from the old array to the new array 
        ctypes.memmove(new_array, source.contents, ctypes.sizeof(ctypes.c_int) * len(source.contents))

        # Return the new array (since we can't modify the original in-place)
        return new_array


if __name__ == "__main__":
    arr = (ctypes.c_int * 5)(18, 23, 24, 25, 26)
    print("Original array:", list(arr))

    arrobj = OurArray()
    resized_arr = arrobj.resize(ctypes.pointer(arr), 10)

    print("Resized array:", list(resized_arr))


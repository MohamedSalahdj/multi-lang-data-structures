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
    
    def get_at(self, source, index: int):
        if index < 0 or index >= len(source.contents):
            raise IndexError("Index out of bounds")
        
        element_ptr = ctypes.cast(source, ctypes.POINTER(ctypes.c_int))
        return element_ptr[index]           


if __name__ == "__main__":
    arr = (ctypes.c_int * 5)(18, 23, 24, 25, 26)
    print("Original array:", list(arr))

    arrobj = OurArray()
    resized_arr = arrobj.resize(ctypes.pointer(arr), 10)

    print("Resized array:", list(resized_arr))

    item = arrobj.get_at(ctypes.pointer(arr), 3)
    print("Element at index 3:", item)


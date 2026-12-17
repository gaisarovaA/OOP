class MyStorage:
    def __init__(self):
        self.__objects = []
    def __iter__(self):
        return iter(self.__objects)
    def add(self, object):
        self.__objects.append(object)
    def remove_selected(self):
        self.__objects = [object for object in self.__objects if not object.is_selected()]
    def clear_selection(self):
        for object in self.__objects:
            object.set_selected(False)
    def find_all_at(self, point):
        return [object for object in self.__objects if object.contains(point)]


class Image:
    total = 0
    def __init__(self, resolution, title, extension):
        self.resolution = resolution
        self.title = title
        self.extension = extension
        Image.total += 1
        print(f"Created a new photo: {resolution}, {title}, {extension}")
        print(f"total com = {self.total}")

    def resize(self, new_resolution):
        self.resolution = new_resolution
        print(f"Resolution of photo '{self.title}' has been changed, new is : {self.resolution}")

    def __str__(self):
        return self.resolution + ' ' + self.extension + ' ' + self.title

exp1 = Image("1920x1080", 'Photo1', 'pp1')
exp2 = Image("1920x1080", 'Photo2', 'px2')
exp3 = Image("1920x1080", 'Photo3', 'ppp3')
exp1.resize("800x420")
exp3.resize("1440x1080")

print(exp1)


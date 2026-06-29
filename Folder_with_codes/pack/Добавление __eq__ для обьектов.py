class Comment:
    def __init__(self, text):
        self.text = text
        self.qty = 0

    def upvote(self):
        self.qty += 1
    
    def __eq__(self, other):
        return self.text.__eq__(other.text) and \
               self.qty.__eq__(other.qty)



first_com = Comment("Tetra")
second_com = Comment("Tetra")
first_com.upvote()
second_com.upvote()

print(first_com == second_com)
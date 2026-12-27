"""Second recipient, built by changing what a letter is.
Inheritance leaves the earlier criterion of relevance and its tests intact."""
from visiting import Visitor

class WithSigns(Visitor):
    def receive(self,signal):
        row=super().receive(signal)
        # Occurrences can be compared by both the visit and its return.
        self.strokes[-1]=(self.strokes[-1],signal)
        return row

    def unexamined(self,x,moves):
        # Reproduce the visits. The other members of the desired letters
        # are anticipated, never passed to the surface.
        need_start=() if self.strokes and self.strokes[-1][0]==x else (x,)
        return need_start+tuple(a for a,v in moves)+(x,)

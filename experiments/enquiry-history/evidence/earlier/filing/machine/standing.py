"""Resume the earlier duty on a family of conjectures now in service."""
from .borrowing import Borrow
from .itinerary import same_call

class Stand(Borrow):
    def after(self,live,handles):
        movement,record=super().after(live,handles)
        if same_call(live) is None:return movement,record
        verdicts=record['judgements']
        keep=[i for i,x,state,grounds in verdicts if state!='blocked']
        if keep and len(keep)<len(verdicts):
            before=self.adopted
            self.install([before[i] for i in keep])
            movement,updated=super().after(live,handles)
            return movement,dict(updated,formerly=record,standing=keep)
        return movement,record

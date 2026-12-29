"""A continuing recipient of the first fixed link for a language operation."""
from apparatus import Handover


class First:
    def __init__(self):
        self.operation = None
        self.accepted = False
        self.entry = None
        self.blocked = False

    def update(self, source):
        """Only a new subject releases the register. Return a write if made."""
        if source.link.status == "conflict":
            self.blocked = True
            return
        if self.blocked or source.target is None:
            return
        if self.operation != source.target:
            self.operation = source.target
            self.entry = None
            self.accepted = False
        if self.accepted or source.link.status != "fixed":
            return
        self.entry = source.link.reference
        self.accepted = True
        return self.entry

    def transfer(self, source):
        if not source.ready():
            raise ValueError("private inputs for the movement have not arrived")
        selected = None if self.blocked else self.entry
        return Handover(tuple(source.field.entries), source.speech.sign(),
                        source.math.total, selected).packet()

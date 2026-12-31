"""Mattoni per scrivere RML (il formato di testo di Rive): elementi annidati e identificativi."""


class El:
    """Elemento RML: etichetta, attributi, figli."""
    def __init__(self, tag, **attr):
        self.tag, self.attr, self.figli = tag, {k: v for k, v in attr.items() if v is not None}, []

    def add(self, *figli):
        self.figli.extend(f for f in figli if f is not None)
        return self

    @staticmethod
    def _val(v):
        if isinstance(v, bool):
            return "true" if v else "false"
        if isinstance(v, float):
            s = ("%.6f" % v).rstrip("0").rstrip(".")
            return "0" if s in ("-0", "") else s
        return str(v)

    def xml(self, rientro=0):
        a = "".join(' %s="%s"' % (k, self._val(v)) for k, v in self.attr.items())
        sp = "    " * rientro
        if not self.figli:
            return "%s<%s%s/>\n" % (sp, self.tag, a)
        return "%s<%s%s>\n%s%s</%s>\n" % (sp, self.tag, a, "".join(f.xml(rientro + 1) for f in self.figli), sp, self.tag)


class Ids:
    """Identificativi "0:n" in ordine, con un nome per ritrovarli."""
    def __init__(self):
        self.n = 100
        self.nomi = {}

    def nuovo(self, nome=None):
        self.n += 1
        i = "0:%d" % self.n
        if nome:
            assert nome not in self.nomi, nome
            self.nomi[nome] = i
        return i

    def __getitem__(self, nome):
        return self.nomi[nome]

    def __contains__(self, nome):
        return nome in self.nomi

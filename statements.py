def argument(theorems, conclusion):
    wrapped = [f'({i})' for i in theorems]
    conjunction = ' ∧ '.join(wrapped)
    return f'⊡({conjunction}) → ({conclusion})'

cb2 = 'C₂ ∧ ¬D₂'

db2 = 'D₂ ∧ ¬C₂'

fb_template = (
        '(C{x} ↔ □□C{y} ≼ □(□D{y} ≺ □D{x}))'
        ' ∧ '
        '(D{x} ↔ □(□D{y} ≺ □D{x}) ≺ □□C{y})'
)

fb1 = fb_template.format(x = '₁', y = '₂')
fb2 = fb_template.format(x = '₂', y = '₁')

print('vs_cb,', end='')
print(argument([fb1, cb2], '□C₁'))
print('vs_db,', end='')
print(argument([fb1, db2], '□□D₁'))
persistence_lemmas = ['C₁ → □C₁',
                      'C₂ → □C₂']
print('persistence_1,', end='')
print(argument([fb1, fb2], persistence_lemmas[0]))
print('persistence_2,', end='')
print(argument([fb1, fb2], persistence_lemmas[1]))
main_lemma = '(□□C₁ ∧ □□C₂ ∧ ¬□⊥) → (C₁ ∧ C₂)'
print('main_lemma,', end='')
print(argument([fb1, fb2], main_lemma))
print('vs_fb,', end='')
print(argument([main_lemma] + persistence_lemmas, '□C₁'))

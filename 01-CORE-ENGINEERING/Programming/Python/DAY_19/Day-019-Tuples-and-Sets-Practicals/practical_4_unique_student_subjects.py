a={'Python','C','Java','Rust'}
b={'C','Dart','JavaScript','C++'}
print(f"Both studies:{a.intersection(b)}")
print(f"Only by one student:{a-b}")
print(f'Both students different subjects: {a.symmetric_difference(b)}')
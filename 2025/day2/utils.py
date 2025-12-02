def read_chunk(input, sep=',',  size=10):
    chunk = ''
    while (data := input.read(size)):
        while (pos := data.find(sep)) != -1:
            yield chunk + data[:pos]
            data = data[pos+1:]
            chunk = ''

        chunk += data
    yield chunk
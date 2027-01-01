// all: each character that Go folds together with others, as "code point<TAB>lowest code point of its group". go run all.go
package main

import (
	"fmt"
	"unicode"
)

func main() {
	fmt.Println("# Unicode", unicode.Version)
	for r := rune(0); r <= unicode.MaxRune; r++ {
		low := r
		for f := unicode.SimpleFold(r); f != r; f = unicode.SimpleFold(f) {
			low = min(low, f)
		}
		if unicode.SimpleFold(r) != r {
			fmt.Printf("%04X\t%04X\n", r, low)
		}
	}
}

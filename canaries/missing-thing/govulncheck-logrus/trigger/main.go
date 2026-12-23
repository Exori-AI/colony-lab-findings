package main

import (
	"fmt"
	"io"
	"strings"

	"github.com/Sirupsen/logrus"
)

// CVE-2025-65637: one line over 64KB with no newline stops the log writer for good.
func main() {
	l := logrus.New()
	l.Out = io.Discard
	w := l.Writer()
	_, err := fmt.Fprintln(w, "short line")
	fmt.Println("before:", err)
	_, err = w.Write([]byte(strings.Repeat("a", 70000)))
	fmt.Println("70,000 characters, no newline:", err)
	_, err = fmt.Fprintln(w, "short line")
	fmt.Println("after:", err)
}

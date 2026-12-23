package main

import (
	"fmt"

	"github.com/sirupsen/logrus"
)

func main() {
	w := logrus.New().Writer()
	fmt.Fprintln(w, "hello")
	w.Close()
}

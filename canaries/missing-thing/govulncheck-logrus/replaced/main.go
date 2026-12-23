package main

import (
	"fmt"

	"github.com/Sirupsen/logrus"
)

func main() {
	w := logrus.New().Writer()
	fmt.Fprintln(w, "hello")
	w.Close()
}

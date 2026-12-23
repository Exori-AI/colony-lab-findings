module example.com/replacedtrigger

go 1.26.0

require github.com/Sirupsen/logrus v1.0.0

require (
	github.com/konsorten/go-windows-terminal-sequences v1.0.1 // indirect
	github.com/sirupsen/logrus v1.10.2 // indirect
	github.com/stretchr/testify v1.12.1 // indirect
	golang.org/x/sys v0.13.0 // indirect
)

replace github.com/Sirupsen/logrus => github.com/sirupsen/logrus v1.4.1

import Carousel from "react-multi-carousel";
import "react-multi-carousel/lib/styles.css";
import slider1 from "../assets/images/slider0.jpeg"
import slider2 from "../assets/images/slider1.jpeg"
import slider4 from "../assets/images/slider3.jpeg"
import slider5 from "../assets/images/slider4.jpeg"

const Slider = () => {
	const responsive = {

		desktop: {
			breakpoint: { max: 3000, min: 1024 },
			items: 1
		},
		tablet: {
			breakpoint: { max: 1024, min: 464 },
			items: 1
		},
		mobile: {
			breakpoint: { max: 464, min: 0 },
			items: 1
		}
	}
	return (
		<div className="relative overflow-hidden z-1">
			<Carousel
				responsive={responsive}
				showDots={true}
				infinite={true}
				arrows={false}
				autoPlay={true}
				swipeable={true}
				draggable={true}
				autoPlaySpeed={3000}
			>
		
				<div><img src={slider1} alt="slider0"  /></div>
				<div><img src={slider2} alt="slider1"  /></div>
				<div><img src={slider4} alt="slider3" /></div>
				<div><img src={slider5} alt="slider4" /></div>
 			</Carousel>
		</div>
	)
}

export default Slider

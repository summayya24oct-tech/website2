<section>
<img class="my slides" src="image1.jpg" style="height:500px; width:1340px;">
 <img class="my slides" src="image2.jpg" style="height:500px; width:1340px;">
<img class="my slides" src="image3.jpg" style="height:500px; width:1340px;">
</section>
<script>
//automatic slideshow - change image every 3 seconds
var myindex =0;
carousel();

function carousel(){
 var i;
 var x =document.getelementsbyclassname("mySlides");
 for (i = 0 <x.lenght; i++){
  x[i].style.display ="none";
 }
 myindex++;
 if (myIndex >  x.length) {myIndex = 1}
 X[myIndex-1].style.display - "block";
 setTimeout(carousel, 3000);
}
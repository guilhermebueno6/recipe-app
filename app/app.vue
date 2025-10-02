<template>
  <div class="container mx-auto p-4">
    <h1 class="text-3xl font-bold mb-4">My Recipes</h1>
    <div v-if="recipe">
      <RecipeCard :recipe="recipe" />
    </div>
    <div v-else>
      <p>Loading recipe...</p>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import RecipeCard from '~/components/RecipeCard.vue'
import sampleRecipe from '~/data/sample-recipe.json'
import { db } from '~/plugins/firebase.js'
import { doc, getDoc } from "firebase/firestore";

const recipe = ref(null)

onMounted(async () => {
  // In a real app, you would fetch from Firestore like this:
  // try {
  //   const docRef = doc(db, "recipes", "sample-recipe-id"); // Replace with your actual document ID
  //   const docSnap = await getDoc(docRef);
  //   if (docSnap.exists()) {
  //     recipe.value = docSnap.data();
  //   } else {
  //     console.log("No such document!");
  //     // For now, fall back to sample data if Firestore is not configured
  //     recipe.value = sampleRecipe;
  //   }
  // } catch (error) {
  //   console.error("Error fetching document: ", error);
  //   // For now, fall back to sample data if there's an error
  //   recipe.value = sampleRecipe;
  // }

  // For this foundational step, we will use the local sample data directly.
  recipe.value = sampleRecipe;
});
</script>